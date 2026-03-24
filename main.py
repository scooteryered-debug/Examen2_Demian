from clases.herencia2.robotSoldador import RobotSoldador
from clases.herencia2.robotPickAndPlace import RobotPickAndPlace

def main():
    sold = RobotSoldador("Soldador Industrial", "R001", 6, "Activo", "MIG")
    pick = RobotPickAndPlace("Pick and Place", "R002", 4, "Activo", 10)
    
    print(sold)
    print("")
    sold.fnIniciar()
    sold.fnDetener()
    sold.fnMostrarInformación()
    sold.fnSoldar()
    
    print("")
    print("")
    
    print(pick)
    print("")
    pick.fnIniciar()
    pick.fnDetener()
    pick.fnMostrarInformación()
    pick.fnMoverObjeto()
    
if __name__ == "__main__":
    main()