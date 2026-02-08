from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

def similarity_score(resume_text, jd_text):

    resume_emb = model.encode(resume_text, convert_to_tensor=True)
    jd_emb = model.encode(jd_text, convert_to_tensor=True)

    score = util.cos_sim(resume_emb, jd_emb)
    return round(float(score[0][0]) *100, 2)