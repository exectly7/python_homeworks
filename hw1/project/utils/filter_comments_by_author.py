from typing import List
from models.comment import Comment
from models.user import User


def filter_comments_by_author(comments: List[Comment], author: User) -> List[Comment]:
    return [x for x in comments if x.author_id == author.id]
