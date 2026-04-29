from flask import Blueprint, request, jsonify
from app.services.bio_service import create_bio, get_all_bios, delete_bio

bio_bp = Blueprint("bio", __name__)


@bio_bp.route("/bios/generate", methods=["POST"])
def generate():
    data = request.get_json()

    name = data.get("name")
    profession = data.get("profession")
    experience = data.get("experience")
    skills = data.get("skills")
    tone = data.get("tone")

    if not name:
        return jsonify({"error": "Name is required"}), 400
    if not profession:
        return jsonify({"error": "Profession is required"}), 400
    if not experience:
        return jsonify({"error": "Experience is required"}), 400
    if not skills:
        return jsonify({"error": "Skills is required"}), 400
    if not tone:
        return jsonify({"error": "Tone is required"}), 400
    if tone not in ["formal", "casual"]:
        return jsonify({"error": "Tone harus formal atau casual"}), 400

    try:
        result = create_bio(name, profession, experience, skills, tone)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@bio_bp.route("/bios", methods=["GET"])
def get_all():
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=100, type=int)
    data = get_all_bios(page=page, per_page=per_page)
    return jsonify(data)


@bio_bp.route("/bios/<int:bio_id>", methods=["DELETE"])
def delete(bio_id):
    try:
        deleted = delete_bio(bio_id)
        if not deleted:
            return jsonify({"error": f"Bio dengan id {bio_id} tidak ditemukan"}), 404
        return jsonify({"message": f"Bio id {bio_id} berhasil dihapus"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
