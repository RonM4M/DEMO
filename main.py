from fastapi import FastAPI
app = FastAPI()
@app.get('/')
def index():
    return {'data':{'name':'Nigel','age':25}}

@app.get('/blog')
def display(limit,published: bool):
    if published:
        return {'data':f'{limit} published blogs'}
    else:
        return {'data':f'{limit} blogs'}

@app.get('/about')
def about():
    return {'data':'about page'}

@app.get('/robots.txt')
def hidden():
    return {'data':'hidden files'}

@app.get('/detail/{id}')
def detail(id: int):
    if id > 45:
        return {'data':id}
    else:
        return {'data':'Not eligible'}