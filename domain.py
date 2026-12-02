from datetime import date
TITLE = 'Imagina_ai · Atelier de oficinas'
INTRO = 'Organize atividades criativas, acompanhe devolutivas e compare desenhos com os resultados enviados.'
FIELDS = [('date','Data da oficina','date',None), ('location','Código da oficina (sem nomes)','text',None), ('category','Tema do desenho','text',None), ('status','Etapa','select',['Recebido','Em criação','Devolvido']), ('minutes','Minutos de facilitação','number',(0,10000)), ('origin','Origem do resultado','select',['Ainda sem resultado','Manual','IA externa revisada'])]
METHOD = 'Atividades = registros individuais, não crianças únicas. Taxa de devolução = atividades devolvidas ÷ atividades registradas no período da oficina. Tempo = minutos de facilitação informados. Não medimos autoestima, qualidade artística ou efeitos psicológicos.'
IMAGE_WORKFLOW = True
def validate_business(row):
    if row['date'] > date.today().isoformat():
        raise ValueError('Oficinas realizadas não podem ter data futura.')
    if row['status'] == 'Devolvido' and row['origin'] == 'Ainda sem resultado':
        raise ValueError('Informe a origem do resultado antes de marcar como devolvido.')
def metrics(rows):
    done = sum(r['status']=='Devolvido' for r in rows)
    return [('Atividades', str(len(rows))), ('Devolvidas', str(done)), ('Taxa de devolução', f'{done/len(rows):.0%}' if rows else '—'), ('Facilitação', f"{sum(r['minutes'] for r in rows):.0f} min")]
def measure(row):
    return 1
MEASURE_LABEL = 'Atividades registradas'
DEMO = [dict(date=date.today().isoformat(), location='OFICINA-DEMO', category='Jardim imaginário', status='Devolvido', minutes=20.0, origin='Manual'),dict(date=date.today().isoformat(), location='OFICINA-DEMO', category='Cidade do futuro', status='Em criação', minutes=10.0, origin='Ainda sem resultado')]
