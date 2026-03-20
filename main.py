import io
import numpy as np
import rembg
from PIL import Image
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import StreamingResponse

app = FastAPI()

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

def allowed_file(filename: str) -> bool:
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.post("/upload-image")
async def upload_imagem(file: UploadFile = File(...)):
    try:
        # Verifica se o arquivo tem uma extensão válida
        if not file.filename or not allowed_file(file.filename):
            raise HTTPException(status_code=400, detail="Tipo de arquivo não suportado. Use PNG, JPG ou JPEG")
        
        # Lê o arquivo
        input_file = await file.read()
        
        # Processa a imagem
        input_image = Image.open(io.BytesIO(input_file))
        input_array = np.array(input_image)
        output_array = rembg.remove(input_array)
        output_image = Image.fromarray(output_array)
        
        # Prepara a resposta
        buffered = io.BytesIO()
        output_image.save(buffered, format='PNG')  # Corrigido: 'format' em vez de 'formato'
        buffered.seek(0)

        return StreamingResponse(buffered, media_type='image/png')
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao processar imagem: {str(e)}")