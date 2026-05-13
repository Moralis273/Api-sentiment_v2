from app.database import Base,engine
from app.models.prediction import Prediction

def main():
    Base.metadata.create_all(bind=engine)
    print("Tables created")
    
if __name__=="__main__":
    main()