class Gadget(object):
  pembuat = [] # variabel bersama
  
  def __init__(self):
    self.fitur = [] # variabel pribadi
    
  def tambah_fitur(self, fitur):
    self.fitur.append(fitur)
 
  def tambah_pembuat(self, pembuat):
    self.pembuat.append(pembuat)

hp = Gadget()
tablet = Gadget()

hp.tambah_pembuat("Apple")
tablet.tambah_pembuat("Samsung")

# pembuat di ke dua objek memiliki nilai yg sama
print ("hp.pembuat: " + str(hp.pembuat)) 
print ("tablet.pembuat: " + str(tablet.pembuat))

hp.tambah_fitur("Telepon")
tablet.tambah_fitur("Layar Besar")

# fitur di ke dua objek berbeda
print ("hp.fitur: " + str(hp.fitur))
print ("tablet.fitur: " + str(tablet.fitur))