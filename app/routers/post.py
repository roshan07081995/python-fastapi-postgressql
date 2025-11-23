from fastapi import Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from .. import models, schemas
from .. database import get_db
from .. import oauth
from sqlalchemy import func
from typing import Optional
router = APIRouter(prefix="/posts", tags=["Posts"])

# @router.get("/", response_model=list[schemas.Post])
@router.get("/", response_model=list[schemas.PostWithVotes])
# async def get_posts(db: Session  = Depends(get_db), current_user: int = Depends(oauth.get_current_user), limit: int = 10, skip: int = 0, search: str = ""):
#     my_posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
#     return my_posts
async def get_posts(db: Session  = Depends(get_db), current_user: int = Depends(oauth.get_current_user), limit: int = 10, skip: int = 0, search:Optional[str]= ""):
    results= (db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all())
    return results

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.PostResponse)
async def create_posts(payload: schemas.CreatePost, db: Session  = Depends(get_db), current_user: int = Depends(oauth.get_current_user), limit: int = 10):
    post_dict = models.Post(owner_id = current_user.id, **payload.dict())
    db.add(post_dict)
    db.commit()
    db.refresh(post_dict)
    return post_dict


@router.get("/latest", response_model=schemas.Post)
async def get_latest_post(db: Session  = Depends(get_db), current_user: int = Depends(oauth.get_current_user)):
    latest_post = db.query(models.Post).order_by(models.Post.created_at.desc()).first()
    return latest_post

@router.get("/{id}", response_model=schemas.PostWithVotes)
async def get_post(id: int, db: Session  = Depends(get_db), current_user: int = Depends(oauth.get_current_user)):
    post = (db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id)).filter(models.Post.id == id).first()
    if post:
        return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} was not found")


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(id: int, db: Session  = Depends(get_db), current_user: int = Depends(oauth.get_current_user)):
    deleted_post = db.query(models.Post).filter(models.Post.id == id).first()
    if deleted_post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} does not exist")
    if deleted_post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")
    db.delete(deleted_post)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}", response_model=schemas.PostResponse)
async def update_post(id: int, payload: schemas.UpdatePost, db: Session  = Depends(get_db), current_user: int = Depends(oauth.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} does not exist")
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")
    post_query.update(payload.dict())
    db.commit()
    return post_query.first()

@router.get("/sqlalchemy")
async def test_post(db: Session  = Depends(get_db)):
    posts = db.query(models.Post).all()
    return posts