from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from matcher.skills import extract_skills

# Load model once
model = SentenceTransformer("all-MiniLM-L6-v2")


def experience_score(candidate_exp, required_exp):
    if candidate_exp >= required_exp:
        return 1.0
    return candidate_exp / required_exp


def rank_resumes(resumes, job_description, required_experience):
    texts = [job_description] + [r["text"] for r in resumes]
    embeddings = model.encode(texts)

    jd_embedding = embeddings[0]
    resume_embeddings = embeddings[1:]

    jd_skills = extract_skills(job_description)
    results = []

    for i, resume in enumerate(resumes):
        semantic_score = cosine_similarity(
            [resume_embeddings[i]],
            [jd_embedding]
        )[0][0]

        resume_skills = extract_skills(resume["text"])
        matched_skills = list(set(jd_skills) & set(resume_skills))

        skill_score = (
            len(matched_skills) / len(jd_skills)
            if jd_skills else 0
        )

        exp_score = experience_score(
            resume["experience"],
            required_experience
        )

        final_score = (
            0.5 * semantic_score +
            0.3 * skill_score +
            0.2 * exp_score
        )

        results.append({
    "name": resume["name"],
    "final_score": round(float(final_score), 2),
    "breakdown": {
        "semantic_score": round(float(semantic_score), 2),
        "skill_score": round(float(skill_score), 2),
        "experience_score": round(float(exp_score), 2),
        "matched_skills": matched_skills
    }
})


    results.sort(key=lambda x: x["final_score"], reverse=True)
    return results
