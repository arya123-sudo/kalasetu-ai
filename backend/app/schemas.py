from pydantic import BaseModel,Field
from typing import Any
class AgentResult(BaseModel):
    agent:str; mode:str="deterministic"; status:str="ok"; output:dict[str,Any]={}; warnings:list[str]=[]
class SaathiInput(BaseModel): text:str=""; language:str="kn-IN"
class ProfileInput(BaseModel): name:str=""; art_forms:list[str]=[]; fee:int|None=None; location:str=""; languages:list[str]=[]; evidence:list[str]=[]
class EventInput(BaseModel): text:str=""; art_form:str=""; location:str=""; budget:int|None=None; artists_needed:int=1; language:str="Kannada"
class MatchingInput(BaseModel): event:EventInput; artists:list[dict[str,Any]]
class QuotationInput(BaseModel): artist_fee:int=Field(gt=0); counter_offer:int|None=None
class ExecutionInput(BaseModel): stage:str="pending"; advance_paid:bool=False; performed:bool=False
