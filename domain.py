from datetime import date
TITLE = 'Imagina AI · Creative workshops'
INTRO = 'Organize creative workshops, track returned artwork and compare original drawings with uploaded results.'
FIELDS = [('date','Workshop date','date',None), ('location','Workshop code (no names)','text',None), ('category','Drawing theme','text',None), ('status','Stage','select',['Received','In progress','Returned']), ('minutes','Facilitation minutes','number',(0,10000)), ('origin','Result source','select',['No result yet','Manual','Reviewed external AI'])]
METHOD = 'Activities count records, not unique children. Return rate = returned activities / recorded activities in the workshop period. Time is operator-entered facilitation minutes. This does not measure self-esteem, artistic quality or psychological effects.'
IMAGE_WORKFLOW = True
def validate_business(row):
    if row['date'] > date.today().isoformat():
        raise ValueError('Completed workshops cannot have future dates.')
    if row['status'] == 'Returned' and row['origin'] == 'No result yet':
        raise ValueError('Provide the result source before marking an activity as returned.')
def metrics(rows):
    done = sum(r['status']=='Returned' for r in rows)
    return [('Activities', str(len(rows))), ('Returned', str(done)), ('Return rate', f'{done/len(rows):.0%}' if rows else '—'), ('Facilitation', f"{sum(r['minutes'] for r in rows):.0f} min")]
def measure(row):
    return 1
MEASURE_LABEL = 'Recorded activities'
DEMO = [dict(date=date.today().isoformat(), location='DEMO-WORKSHOP', category='Imaginary garden', status='Returned', minutes=20.0, origin='Manual'),dict(date=date.today().isoformat(), location='DEMO-WORKSHOP', category='City of the future', status='In progress', minutes=10.0, origin='No result yet')]

# Normalize historic Portuguese enum values when reading legacy SQLite/CSV data.
LEGACY_VALUES = {'status': {'Recebido': 'Received', 'Em criação': 'In progress', 'Devolvido': 'Returned'}, 'origin': {'Ainda sem resultado': 'No result yet', 'IA externa revisada': 'Reviewed external AI'}}
