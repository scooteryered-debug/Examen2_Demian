class RobotIndustrial(object):
    def __init__(self, nombre, codigo, numeroEjes, estado):
        self.nombre = nombre
        self.codigo = codigo
        self.numeroEjes = numeroEjes
        self.estado = estado
        
    def __str__(self):
        return "Nombre :" + self.nombre + "\n" + "Código: " + self.codigo + "\n" + "Número de Ejes: " + str(self.numeroEjes) + "\n" + "Estadp: " + self.estado
    
    def fnIniciar(self):
        print("Iniciando Robot...")
    
    def fnDetener(self):
        print("Deteniendo Robot...")
    
    def fnMostrarInformación(self):
        print("Mostrando Información... ")
        