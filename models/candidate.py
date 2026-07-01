from pydantic import BaseModel
from typing import List,Dict
class CandidateProfile(BaseModel):
    candidate_id:str=""
    name:str=""
    email:str=""
    phone:str=""
    city:str=""
    skills:List[str]=[]
    education:str=""
    experience:str=""
    confidence:Dict[str,float]={}
    source:Dict[str,str]={}
