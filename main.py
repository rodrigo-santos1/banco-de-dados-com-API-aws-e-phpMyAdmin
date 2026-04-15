from fastapi import FastAPI, Depends, HTTPException
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import engine, get_db
from database import colecao_recados

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Sistema Escolar", \
description="Operações do banco bd_escola")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/estados/", response_model=List[schemas.EstadoResponse])
def listar_estados(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    lista = db.query(models.Estado).offset(skip).limit(limit).all()
    return lista
    
@app.get("/estados/{cod_estado}", response_model=schemas.EstadoResponse)
def buscar_estado(cod_estado: int, db: Session = Depends(get_db)):
    estado = db.query(models.Estado).filter(models.Estado.cod_estado == cod_estado).first()
    if estado is None:
        raise HTTPException(status_code=404, detail="Estado Inexistente.")
    return estado

# Rota para Criar um novo Registro (POST)
@app.post("/estados/", response_model=schemas.EstadoResponse, status_code=201)
def criar_estado(estado: schemas.EstadoCreate, db: Session = Depends(get_db)):
    novo_estado = models.Estado(
        nome_estado=estado.nome_estado,
        sigla_estado=estado.sigla_estado
    )
    db.add(novo_estado)
    db.commit()
    db.refresh(novo_estado)
    return novo_estado    
    
# Rota para Atualizar um Registro (PUT)
@app.put("/estados/{cod_estado}", response_model=schemas.EstadoResponse)
def atualizar_estado(cod_estado: int, estado_novo: schemas.EstadoCreate, db: Session = Depends(get_db)):
    estado = db.query(models.Estado).filter(models.Estado.cod_estado == cod_estado).first()
    if estado is None:
        raise HTTPException(status_code=404, detail="Estado Inexistente.")
    
    estado.nome_estado = estado_novo.nome_estado
    estado.sigla_estado = estado_novo.sigla_estado
    
    db.commit()
    db.refresh(estado)
    return estado

# Rota para Excluir um Registro (DELETE)
@app.delete("/estados/{cod_estado}", status_code=204)
def deletar_estado(cod_estado: int, db: Session = Depends(get_db)):
    estado = db.query(models.Estado).filter(models.Estado.cod_estado == cod_estado).first()
    if estado is None:
        raise HTTPException(status_code=404, detail="Estado Inexistente.")
    
    db.delete(estado)
    db.commit()
    return None
    
# Rota para Listar Cidades Amplamente
@app.get("/cidades/", response_model=List[schemas.CidadeResponse])
def listar_cidades(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    lista_cidades = db.query(models.Cidade).offset(skip).limit(limit).all()
    return lista_cidades
    
# Rota para Buscar Isoladamente Uma Cidade Específica 
@app.get("/cidades/{cod_cidade}", response_model=schemas.CidadeResponse)
def buscar_cidade(cod_cidade: int, db: Session = Depends(get_db)):
    cidade = db.query(models.Cidade).filter(models.Cidade.cod_cidade == cod_cidade).first()
    if cidade is None:
        raise HTTPException(status_code=404, detail="Cidade Inexistente no Banco.")
    return cidade
    
@app.get("/alunos/", response_model=List[schemas.AlunoResponse])
def listar_alunos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    lista_alunos = db.query(models.Aluno).filter(models.Aluno.ativo_aluno == True).\
    offset(skip).limit(limit).all()
    return lista_alunos
    
@app.post("/alunos/", response_model=schemas.AlunoResponse, status_code=201)
def criar_aluno(aluno: schemas.AlunoCreate, db: Session = Depends(get_db)):
    cidade_existe = db.query(models.Cidade).\
    filter(models.Cidade.cod_cidade == aluno.cod_cidade).first()
    if cidade_existe is None:
        raise HTTPException(status_code=404, detail="Matrícula negada: Cidade não existe.")
    novo_aluno = models.Aluno(**aluno.model_dump())
    db.add(novo_aluno)
    db.commit()
    db.refresh(novo_aluno)
    return novo_aluno

@app.delete("/alunos/{cod_aluno}")
def exclusao_corporativa_aluno(cod_aluno: int, db: Session = Depends(get_db)):
    aluno = db.query(models.Aluno).filter(models.Aluno).filter(models.Aluno.cod_aluno == cod_aluno).first()
    if aluno is None:
        raise HTTPException(status_code=404, detail="Aluno Inexistente.")
    
    aluno.ativo_aluno = False
    db.comit()
    return{"informativo_padrao":"Aluno inativo"}
    
# Atualizar Dados Cadastrais do Aluno
@app.put("/alunos/{cod_aluno}", response_model=schemas.AlunoResponse)
def atualizar_aluno(cod_aluno: int, aluno_novo: schemas.AlunoCreate, db: Session = Depends(get_db)):
    aluno = db.query(models.Aluno).filter(models.Aluno.cod_aluno == cod_aluno).first()
    if aluno is None:
        raise HTTPException(status_code=404, detail="Perfil Estudantil não registrado e nunca encontrado.")
        
    cidade_existe = db.query(models.Cidade).filter(models.Cidade.cod_cidade == aluno_novo.cod_cidade).first()
    if cidade_existe is None:
        raise HTTPException(status_code=404, detail="Alteração Categórica Recusada: Número referencial de cidade errôneo de preenchimento.")

    aluno.nome_aluno = aluno_novo.nome_aluno
    aluno.email_aluno = aluno_novo.email_aluno
    aluno.idade_aluno = aluno_novo.idade_aluno
    aluno.cod_cidade = aluno_novo.cod_cidade
    aluno.data_cadastro_aluno = aluno_novo.data_cadastro_aluno
    aluno.ativo_aluno = aluno_novo.ativo_aluno
    
    db.commit()
    db.refresh(aluno)
    return aluno
    

@app.post("/cursos/", response_model=schemas.CursoResponse, status_code=201)
def criar_curso(curso: schemas.CursoCreate, db: Session = Depends(get_db)):
    novo_curso = models.Curso(**curso.model_dump())
    db.add(novo_curso)
    db.commit()
    db.refresh(novo_curso)
    return novo_curso


@app.get("/cursos/", response_model=List[schemas.CursoResponse])
def listar_cursos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    lista = db.query(models.Curso).offset(skip).limit(limit).all()
    return lista


@app.get("/cursos/{cod_curso}", response_model=schemas.CursoResponse)
def buscar_curso(cod_curso: int, db: Session = Depends(get_db)):
    curso = db.query(models.Curso).filter(models.Curso.cod_curso == cod_curso).first()
    if curso is None:
        raise HTTPException(status_code=404, detail="Matriz Restringida Erro: Grade curricular codificada inatingível publicamente e inexistente fisicamente operante em bancos.")
    return curso


@app.put("/cursos/{cod_curso}", response_model=schemas.CursoResponse)
def atualizar_curso(cod_curso: int, curso_novo: schemas.CursoCreate, db: Session = Depends(get_db)):
    curso = db.query(models.Curso).filter(models.Curso.cod_curso == cod_curso).first()
    if curso is None:
        raise HTTPException(status_code=404, detail="Manutenção Recusada em Parede Bloqueada: Referência central educacional pretendida encontra-se inatingível e não mapeada localmente.")
    curso.nome_curso = curso_novo.nome_curso
    curso.carga_horaria_curso = curso_novo.carga_horaria_curso
    curso.preco_curso = curso_novo.preco_curso
    db.commit()
    db.refresh(curso)
    return curso


@app.delete("/cursos/{cod_curso}", status_code=204)
def deletar_curso(cod_curso: int, db: Session = Depends(get_db)):
    curso = db.query(models.Curso).filter(models.Curso.cod_curso == cod_curso).first()
    if curso is None:
        raise HTTPException(status_code=404, detail="Operação Restrita Varredora Negada Plenamente: Nenhum objeto de sistema condizente em código real rastreável isoladamente.")
    db.delete(curso)
    db.commit()
    return None
    
@app.post("/recados-mongodb/", status_code=201)
def postar_recado_mural(recado: schemas.RecadoCreate):
    novo_json = recado.model_dump()
    resultado_operacao = colecao_recados.insert_one(novo_json)
    return{
        "status_glorioso": "Recado lançado na coleção!",
        "mongodb_id_unico": str(resultado_operacao.inserted_id)
    }

@app.get("/recados-mongodb/")
def ler_todos_recados():
    arquivos_soltos_em_rede = list(colecao_recados.find({}))
    for arquivos_solto in arquivos_soltos_em_rede:
        arquivos_solto["_id"] = str(arquivos_solto["_id"])
    return arquivos_soltos_em_rede 
    

@app.post("/regioes/", response_model=schemas.RegiaoResponse, status_code=201)
def criar_regiao(regiao: schemas.RegiaoCreate, db: Session = Depends(get_db)):
    nova_regiao = models.Regiao(**regiao.model_dump())
    db.add(nova_regiao)
    db.commit()
    db.refresh(nova_regiao)
    return nova_regiao

@app.get("/regioes/", response_model=List[schemas.RegiaoResponse])
def listar_regioes(db: Session = Depends(get_db)):
    return db.query(models.Regiao).all()


@app.post("/professores/", response_model=schemas.ProfessorResponse, status_code=201)
def criar_professor(professor: schemas.ProfessorCreate, db: Session = Depends(get_db)):
    regiao = db.query(models.Regiao).filter(models.Regiao.cod_regiao == professor.cod_regiao).first()
    if not regiao:
        raise HTTPException(status_code=404, detail="Região não encontrada.")
    novo_prof = models.Professor(**professor.model_dump())
    db.add(novo_prof)
    db.commit()
    db.refresh(novo_prof)
    return novo_prof

@app.get("/professores/", response_model=List[schemas.ProfessorResponse])
def listar_professores(db: Session = Depends(get_db)):
    return db.query(models.Professor).all()

@app.post("/matriculas/", response_model=schemas.MatriculaResponse, status_code=201)
def realizar_matricula(matricula: schemas.MatriculaCreate, db: Session = Depends(get_db)):
    aluno = db.query(models.Aluno).filter(models.Aluno.cod_aluno == matricula.cod_aluno).first()
    curso = db.query(models.Curso).filter(models.Curso.cod_curso == matricula.cod_curso).first()
    prof = db.query(models.Professor).filter(models.Professor.cod_professor == matricula.cod_professor).first()
    if not aluno or not curso or not prof:
        raise HTTPException(status_code=400, detail="Dados de Aluno, Curso ou Professor inválidos.")
    nova_matricula = models.Matricula(**matricula.model_dump())
    db.add(nova_matricula)
    db.commit()
    db.refresh(nova_matricula)
    return nova_matricula

@app.get("/matriculas/", response_model=List[schemas.MatriculaResponse])
def listar_matriculas(db: Session = Depends(get_db)):
    return db.query(models.Matricula).all()