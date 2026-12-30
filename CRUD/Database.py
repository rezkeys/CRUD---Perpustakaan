from . import Operasi


DB_NAME = "data.txt"
TEMPLATE = {
  "pk":"XXXXXX",
  "date_add":"yyyy-mm-dd",
  "judul":225*" ",
  "penulis":225*" ",
  "tahun":"yyyy"
}

def init_console():
  try:
    with open(DB_NAME,"r") as file:
      print("Database tersedia, init done!")
  except:
    print("Database tidak ditemukan, silahkan membuat database baru")
    Operasi.create_first_data()
