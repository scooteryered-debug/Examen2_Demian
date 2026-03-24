from clases.herencia1.robotIndustrial import RobotIndustrial

class RobotSoldador(RobotIndustrial):
    def __init__(self,nombre, codigo, numeroEjes, estado, tipoSoldadura):
        super().__init__(nombre, codigo, numeroEjes, estado)
        self.tipoSoldadura = tipoSoldadura 
        
    def __str__(self):
        return super().__str__() + "\n" + "Tipo de soldadura: " + self.tipoSoldadura 
    
    def fnSoldar(seflf):
        print("Soldando... ")