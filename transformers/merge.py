from models.candidate import CandidateProfile
def merge(c,r):
 return CandidateProfile(candidate_id=str(c["candidate_id"]),name=r["name"] or c["name"],email=r["email"] or c["email"],phone=r["phone"] or c["phone"],city=c["city"],skills=list(dict.fromkeys(c["skills"]+r["skills"])),education=r["education"],experience=r["experience"],confidence={"name":0.95},source={"name":"resume"}).model_dump()