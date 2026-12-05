from fastapi import APIRouter

router = APIRouter(
    prefix='/chat'
)


@router.get('')
def get_chat():
    return {
        'message': 'these all are the chat'
    }


