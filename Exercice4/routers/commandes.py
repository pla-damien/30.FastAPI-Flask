from fastapi import APIRouter, HTTPException, status 
from typing import List
from models.commande import Commande, Item
from db.commande_db import commandes_db
from uuid import UUID

router = APIRouter(prefix="/commandes", tags=["Commandes"])

@router.get("/{commande_id}",response_model=Commande)
def get_commande(commande_id : UUID):
    for commande in commandes_db:
        if commande["order_id"] == str(commande_id):  
            return commande                            
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Commande with ID {commande_id} not found"
    )

@router.post("",response_model=Commande,status_code=status.HTTP_201_CREATED)
async def create_commande(commande : Commande):
        commande_dict = commande.model_dump()
        commandes_db.append(commande_dict)
        return commande

@router.get("", response_model=List[Commande])
async def list_commandes():
    return commandes_db

