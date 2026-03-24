from clases.herencia1.robotIndustrial import RobotIndustrial

class RobotPickAndPlace(RobotIndustrial):
    def __init__(self,nombre, codigo, numeroEjes, estado, capacidadCarga):
        super().__init__(nombre, codigo, numeroEjes, estado)
        self.capacidadCarga = capacidadCarga
        
    def __str__(self):
        return super().__str__() + "\n" + "Capacidad de Carga: " + str(self.capacidadCarga) + "Kg"
    
    def fnMoverObjeto(seflf):
        print("Moviendo Objeto... ")