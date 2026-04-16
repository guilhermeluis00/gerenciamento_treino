from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

#aqui importa as rotas
from app.routers import users, auth


#Configuraçao do FASTAPI

app = FastAPI(
    title="Teste API",
    description="API para teste de autenticação e gerenciamento de usuários",
)
#Criação da Rota de teste
@app.get("/")
def root():
    return {"message": "Bem-vindo à API de teste!"}

#Configuração do CORS para permitir acesso de origens específicas

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # quem pode acessar
    allow_credentials=True,
    allow_methods=["*"],    # GET, POST, PUT...
    allow_headers=["*"],    # headers liberados
)

@app.get("/")
def home():
    return {"mensagem": "CORS funcionando!"}

# Aqui declara na variavel app as rotas dos usuários e autenticação
app.include_router(users.router)
app.include_router(auth.router)
