#
#  Import LIBRARIES
from fastapi import FastAPI

#  Import FILES
#
#  ______________________


app = FastAPI()


@app.get(path="/health")
def health_check() -> dict[str, str]:
    return {"Status": "OK"}


# if __name__ == "__main__":
#     main()
