from app.extensions import SessionLocal
from app.models.bio import Bio
from app.models.bio_request import BioRequest
from app.services.llm_service import generate_from_llm
from app.utils.parser import parse_llm_response


def create_bio(name: str, profession: str, experience: str, skills: str, tone: str):
    session = SessionLocal()
    try:
        prompt = f"""
        Dalam format JSON, buatkan biodata profil profesional untuk:
        - Nama: {name}
        - Profesi: {profession}
        - Pengalaman Kerja: {experience}
        - Keahlian: {skills}
        - Gaya Bahasa: {tone}

        Format:
        {{
            "short_version": "Paragraf singkat 2-3 kalimat untuk headline LinkedIn atau ringkasan CV.",
            "long_version": "Paragraf lengkap 5-7 kalimat untuk bagian About Me di LinkedIn atau CV profesional."
        }}

        Gunakan gaya bahasa {tone}. Tulis dalam Bahasa Indonesia.
        """

        result = generate_from_llm(prompt)
        short_version, long_version = parse_llm_response(result)

        req = BioRequest(
            name=name,
            profession=profession,
            experience=experience,
            skills=skills,
            tone=tone
        )
        session.add(req)
        session.commit()

        bio = Bio(
            short_version=short_version,
            long_version=long_version,
            request_id=req.id
        )
        session.add(bio)
        session.commit()

        return {
            "id": bio.id,
            "short_version": short_version,
            "long_version": long_version,
            "created_at": bio.created_at.isoformat()
        }
    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()


def get_all_bios(page: int = 1, per_page: int = 100):
    session = SessionLocal()
    try:
        query = session.query(Bio, BioRequest).join(
            BioRequest, Bio.request_id == BioRequest.id
        )
        total = query.count()
        rows = (
            query
            .order_by(Bio.id.desc())
            .offset((page - 1) * per_page)
            .limit(per_page)
            .all()
        )
        result = [
            {
                "id": bio.id,
                "name": req.name,
                "profession": req.profession,
                "tone": req.tone,
                "short_version": bio.short_version,
                "long_version": bio.long_version,
                "created_at": bio.created_at.isoformat()
            }
            for bio, req in rows
        ]
        return {
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": (total + per_page - 1) // per_page,
            "data": result
        }
    finally:
        session.close()


def delete_bio(bio_id: int):
    session = SessionLocal()
    try:
        bio = session.query(Bio).filter(Bio.id == bio_id).first()
        if not bio:
            return False
        session.delete(bio)
        session.commit()
        return True
    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()