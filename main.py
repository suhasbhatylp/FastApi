from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from models import Product
from database import session, engine
import db_model 




app = FastAPI()

db_model.Base.metadata.create_all(bind=engine)


# list of products with 4 products like phones, laptops, pens, tables
products = [
    Product(id=1, name="Phone", description="A smartphone", price=699.99, quantity=50),
    Product(id=2, name="Laptop", description="A powerful laptop", price=999.99, quantity=30),
    Product(id=3, name="Pen", description="A blue ink pen", price=1.99, quantity=100),
    Product(id=4, name="Table", description="A wooden table", price=199.99, quantity=20),
]


def get_db():
    db = session()
    try :
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(db_model.Product).count
    if count == 0:
        for product in products:
            db.add(db_model.Product(**product.model_dump()))
        db.commit()
init_db()
  

@app.get("/products/")
def get_all_products(db: Session=Depends(get_db)):
    db = session()
    db_product= db.query(db_model.Product).all()
    return db_product

@app.get('/product/{id}')
def get_product(id:int, db:Session=Depends(get_db)):
    db_product = db.query(db_model.Product).filter(db_model.Product.id == id).first()
    if db_product:
        return db_product
    return {'message : product not found'}

@app.delete('/product/{id}')
def delete(id:int, db:Session=Depends(get_db) ):
    db_product = db.query(db_model.Product).filter(db_model.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return {'msg':"db deleted"}
    return {'message':'product not found'}

@app.put('/product')
def update(id: int, product:Product, db:Session=Depends(get_db)):
    db_product = db.query(db_model.Product).filter(db_model.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return {'msg': "data updated"}
    else:
        return {'message':'product not found'}


