from fastapi import APIRouter, HTTPException, status
from typing import List
from beanie import PydanticObjectId
from models.events import Event, EventUpdate

event_router = APIRouter()

@event_router.get("/", response_model=List[Event])
async def retrieve_all_events():
    events = await Event.find_all().to_list()
    return events

@event_router.get("/{id}")
async def retrieve_event(id: str):
    event = await Event.get(PydanticObjectId(id))
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    return event

@event_router.post("/new")
async def create_event(event: Event):
    await event.create()
    return {"message": "Event created"}

@event_router.put("/{id}")
async def update_event(id: str, body: EventUpdate):
    event = await Event.get(PydanticObjectId(id))
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    update_data = body.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(event, key, value)
    
    await event.save()
    return event

@event_router.delete("/{id}")
async def delete_event(id: str):
    event = await Event.get(PydanticObjectId(id))
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    await event.delete()
    return {"message": "Event deleted"}