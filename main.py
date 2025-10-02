from pyscript import display, document

def BAG_ORDER(e):
     Bags1 = float(document.getElementById("BAG1").value) if document.getElementById("BAG1").checked else 0
     Bags2 = float(document.getElementById("BAG2").value) if document.getElementById("BAG2").checked else 0
     Bags3 = float(document.getElementById("BAG3").value) if document.getElementById("BAG3").checked else 0
     Bags4 = float(document.getElementById("BAG4").value) if document.getElementById("BAG4").checked else 0
     Bags5 = float(document.getElementById("BAG5").value) if document.getElementById("BAG5").checked else 0

     totalprice = Bags1 + Bags2 + Bags3 + Bags4 + Bags5
     Name = str(document.getElementById("NAME").value)
     Address = str(document.getElementById("ADDRESS").value)
     Number = str(document.getElementById("NUMBER").value)
     
     display(f"Name: {Name}", target="named")
     display(f"Address: {Address}", target="adressed")
     display(f"Number: {Number}", target="numbered")
     display(f"Total: {totalprice}₱", target="totaled")