from fastapi import APIRouter
from pydantic import BaseModel

from app.core.logger import logger

router = APIRouter()


class PromptPreview(BaseModel):
    mode: str
    title: str
    description: str
    sample: str


@router.get('/')
def read_root():
    logger.info('This is an example of logging')
    return {'hello': 'world'}


@router.get('/api/prompt-preview', response_model=PromptPreview)
def read_prompt_preview(mode: str = 'prompt'):
    logger.info('Loading prompt preview for mode=%s', mode)

    previews = {
        'prompt': PromptPreview(
            mode='prompt',
            title='Prompt 工作台',
            description='用于整理、调试和复用提示词的入口。',
            sample='请生成一个适合产品发布会首页的中文提示词。',
        ),
        'image2': PromptPreview(
            mode='image2',
            title='Image2 工作台',
            description='用于管理图像生成、图像理解或图像转提示词的入口。',
            sample='上传一张产品图，并生成三版不同风格的视觉提示词。',
        ),
    }

    return previews.get(mode, previews['prompt'])
