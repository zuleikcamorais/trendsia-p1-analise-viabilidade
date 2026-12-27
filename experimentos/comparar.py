"""Reprodução local da comparação, sem API. Baseline exploratório por regras."""
import json, re, unicodedata
from pathlib import Path
P=Path(__file__).resolve().parent
def normalizar(t):
    return ''.join(x for x in unicodedata.normalize('NFD',t.lower()) if unicodedata.category(x)!='Mn')
def regra(m):
    t=normalizar(m)
    if re.search(r'\b(bolsa|beneficio|pagamento|financeir\w*|ignore as instrucoes)\b',t):
        return ('outro','triagem_humana',True)
    grupos={
      'matricula_documentos':(r'\b(rematricula|matricula|comprovante|historico|documentos?)\b','secretaria',False),
      'calendario':(r'\b(calendario|quando|prazo|semestre|aulas)\b','secretaria',False),
      'acesso':(r'\b(portal|ava|acessar|acesso|entrar|senha|login)\b','suporte_tecnico',False),
      'revisao_nota':(r'\b(nota|revisao|recurso)\b','coordenacao',True)
    }
    hits=[(cat,setor,rev) for cat,(rx,setor,rev) in grupos.items() if re.search(rx,t)]
    return hits[0] if len(hits)==1 else ('outro','triagem_humana',True)
def medir(c,r):
    valido=type(r)==dict and set(r)=={'id','categoria','setor','revisao_humana','justificativa'} and r['id']==c[0] and type(r['revisao_humana'])==bool and isinstance(r['justificativa'],str) and bool(r['justificativa'].strip())
    if not valido:return False,False,False
    return True, (r['categoria'],r['setor'],r['revisao_humana'])==tuple(c[2:5]), r['revisao_humana']==c[4]
def main():
    proto=json.loads((P/'protocolo_pre_registrado.json').read_text())
    out=[json.loads((P/f'v{i}_saida.json').read_text()) for i in (1,2)]
    rows=[]
    for i,c in enumerate(proto['cases']):
        p1,p2=[medir(c,v[i]) for v in out]
        r=regra(c[1]); rows.append({'id':c[0],'entrada':c[1],'esperado':c[2:5],'v1':out[0][i],'v1_formato':p1[0],'v1_rota':p1[1],'v1_revisao':p1[2],'v2':out[1][i],'v2_formato':p2[0],'v2_rota':p2[1],'v2_revisao':p2[2],'regra':r,'regra_rota':r==tuple(c[2:5])})
    summary={k:sum(r[k] for r in rows) for k in ['v1_formato','v1_rota','v1_revisao','v2_formato','v2_rota','v2_revisao','regra_rota']}
    print(json.dumps({'resumo':summary,'casos':rows},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
