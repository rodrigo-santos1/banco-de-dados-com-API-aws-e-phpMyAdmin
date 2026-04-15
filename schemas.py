from pydantic import BaseModel
from typing import Optional
from datetime import date
from typing import List

class EstadoBase(BaseModel):
    nome_estado: str
    sigla_estado: str

class EstadoCreate(EstadoBase):
    pass

class EstadoResponse(EstadoBase):
    cod_estado: int

    class Config:
        from_attributes = True
    
class CidadeBase(BaseModel):
    nome_cidade: str
    cod_estado: int
    
class CidadeCreate(CidadeBase):
    pass
    
class CidadeResponse(CidadeBase):
    cod_cidade: int
    
    class Config:
        from_attributes = True
        
class AlunoBase(BaseModel):
    nome_aluno: str
    email_aluno: Optional[str] = None
    idade_aluno: Optional[str] = None
    cod_cidade: int
    data_cadastro_aluno: date
    ativo_aluno: bool = True
    
class AlunoCreate(AlunoBase):
    pass
    
class AlunoResponse(AlunoBase):
    cod_aluno: int
    
    class Config:
        from_attributes = True
        
class CursoBase(BaseModel):
    nome_curso: str
    carga_horaria_curso: int
    preco_curso: float
    
class CursoCreate(CursoBase):
    pass

class CursoResponse(CursoBase):
    cod_curso: int

    class Config:
        from_attributes = True
        
class RecadoBase(BaseModel):
    autor: str
    mensagem: str
    tags: List[str] = []
    alerta_urgente: bool = False

class RecadoCreate(RecadoBase):
    pass 

# Regiões
class RegiaoBase(BaseModel):
    nome_regiao: str

class RegiaoCreate(RegiaoBase):
    pass

class RegiaoResponse(RegiaoBase):
    cod_regiao: int
    class Config:
        from_attributes = True

# Professores
class ProfessorBase(BaseModel):
    nome_professor: str
    email_professor: Optional[str] = None
    salario_professor: float
    cod_regiao: int

class ProfessorCreate(ProfessorBase):
    pass

class ProfessorResponse(ProfessorBase):
    cod_professor: int
    class Config:
        from_attributes = True

# Matrículas
class MatriculaBase(BaseModel):
    cod_aluno: int
    cod_curso: int
    cod_professor: int
    data_matricula: date
    nota_matricula: Optional[float] = None

class MatriculaCreate(MatriculaBase):
    pass

class MatriculaResponse(MatriculaBase):
    cod_matricula: int
    class Config:
        from_attributes = True