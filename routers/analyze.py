from fastapi import APIRouter, UploadFile, File, Form, HTTPException
import pandas as pd, io
from services.csv_processor import generate_dataset_summary
from services.prompt_builder import build_prompt
from services.bedrock_service import BedrockService

router=APIRouter()

@router.post('/analyze')
async def analyze(
    system_prompt:str=Form(...),
    user_prompt:str=Form(...),
    support_csv:UploadFile=File(...),
    file_description:UploadFile|None=File(None)
):
    try:
        df=pd.read_csv(io.BytesIO(await support_csv.read()))
        summary=generate_dataset_summary(df)

        desc=''
        if file_description:
            desc=(await file_description.read()).decode(errors='ignore')

        prompt=build_prompt(system_prompt,desc,summary,user_prompt)
        result=BedrockService().analyze(system_prompt,prompt)

        return {'success':True,'result':result}
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))
