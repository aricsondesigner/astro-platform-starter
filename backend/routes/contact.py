from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from datetime import datetime

from ..models import Contact, ContactCreate, APIResponse
from ..database import contacts_repo

router = APIRouter(prefix="/contact", tags=["contact"])

@router.post("/", response_model=APIResponse)
async def send_contact_message(contact: ContactCreate):
    """Send contact message"""
    try:
        contact_dict = contact.dict()
        contact_dict["status"] = "pending"
        contact_dict["created_at"] = datetime.utcnow()
        contact_dict["updated_at"] = datetime.utcnow()
        
        contact_id = await contacts_repo.create(contact_dict)
        
        # Here you could integrate with email service
        # await send_email_notification(contact_dict)
        
        return APIResponse(
            success=True,
            message="Mensagem enviada com sucesso! Responderemos em breve.",
            data={"id": contact_id}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error sending message: {str(e)}")

@router.get("/", response_model=List[Contact])
async def get_contact_messages(
    status: Optional[str] = Query(None, description="Filter by status (pending, replied, closed)"),
    limit: int = Query(50, ge=1, le=100),
    skip: int = Query(0, ge=0)
):
    """Get all contact messages (admin only)"""
    try:
        filter_dict = {}
        if status:
            filter_dict["status"] = status
        
        contacts = await contacts_repo.get_all(
            filter_dict, 
            skip=skip, 
            limit=limit
        )
        
        # Convert ObjectId to string for response
        for contact in contacts:
            contact["id"] = str(contact["_id"])
            del contact["_id"]
        
        # Sort by most recent first
        contacts.sort(key=lambda x: x["created_at"], reverse=True)
        
        return contacts
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching messages: {str(e)}")

@router.get("/{contact_id}", response_model=Contact)
async def get_contact_message(contact_id: str):
    """Get specific contact message"""
    try:
        contact = await contacts_repo.get_by_id(contact_id)
        if not contact:
            raise HTTPException(status_code=404, detail="Message not found")
        
        contact["id"] = str(contact["_id"])
        del contact["_id"]
        return contact
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching message: {str(e)}")

@router.put("/{contact_id}/status", response_model=APIResponse)
async def update_contact_status(contact_id: str, status: str):
    """Update contact message status"""
    try:
        if status not in ["pending", "replied", "closed"]:
            raise HTTPException(status_code=400, detail="Invalid status")
        
        # Check if contact exists
        existing_contact = await contacts_repo.get_by_id(contact_id)
        if not existing_contact:
            raise HTTPException(status_code=404, detail="Message not found")
        
        success = await contacts_repo.update(contact_id, {
            "status": status,
            "updated_at": datetime.utcnow()
        })
        
        if success:
            return APIResponse(
                success=True,
                message=f"Status updated to {status}"
            )
        else:
            raise HTTPException(status_code=500, detail="Failed to update status")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating status: {str(e)}")

@router.get("/stats/summary")
async def get_contact_stats():
    """Get contact statistics"""
    try:
        total_messages = await contacts_repo.count()
        pending_messages = await contacts_repo.count({"status": "pending"})
        replied_messages = await contacts_repo.count({"status": "replied"})
        closed_messages = await contacts_repo.count({"status": "closed"})
        
        return {
            "success": True,
            "data": {
                "total": total_messages,
                "pending": pending_messages,
                "replied": replied_messages,
                "closed": closed_messages
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching stats: {str(e)}")

@router.delete("/{contact_id}", response_model=APIResponse)
async def delete_contact_message(contact_id: str):
    """Delete contact message (admin only)"""
    try:
        # Check if contact exists
        existing_contact = await contacts_repo.get_by_id(contact_id)
        if not existing_contact:
            raise HTTPException(status_code=404, detail="Message not found")
        
        success = await contacts_repo.delete(contact_id)
        if success:
            return APIResponse(
                success=True,
                message="Message deleted successfully"
            )
        else:
            raise HTTPException(status_code=500, detail="Failed to delete message")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting message: {str(e)}")