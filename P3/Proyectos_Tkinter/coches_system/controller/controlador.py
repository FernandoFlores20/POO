from model import cochesBD
from tkinter import messagebox
from view import interfaz
class Controladores():
    @staticmethod
    def insertar_coche(marca,color,modelo,velocidad,potencia,plazas):
        respuesta=cochesBD.Autos.insertar(marca,color,modelo,velocidad,potencia,plazas)
        if respuesta:
            messagebox.showinfo(message="La accion se ha realizado con exito",title="Agregar coche")
        else:
            messagebox.showinfo(message="No se ha podido realizar la accion",title="Ha ocurrido un error",icon="warning")

    @staticmethod
    def mostrar_coche():
        registros=cochesBD.Autos.consultar()
        if len(registros)>0:
            return registros
        else:
            messagebox.showinfo(message="No existe ningun registro por el momento",title="No hay registros",icon="warning")

    @staticmethod
    def actualizar_coche(marca,color,modelo,velocidad,potencia,plazas,id):
        respuesta=cochesBD.Autos.actualizar(marca,color,modelo,velocidad,potencia,plazas,id)
        if respuesta:
            messagebox.showinfo(message=f"Se ha cambiado el coche de id: {id} con exito",title="Modificar coche")
        else:
            messagebox.showinfo(message="No se ha podido realizar la accion",title="Ha ocurrido un error",icon="warning")
    
    @staticmethod
    def eliminar_coche(id):
        respuesta=cochesBD.Autos.eliminar(id)
        if respuesta:
            messagebox.showinfo(message=f"Se ha eliminado el coche de id: {id} con exito",title="Eliminar coche")
        else:
            messagebox.showinfo(message="No se ha podido realizar la accion",title="Ha ocurrido un error",icon="warning")

    @staticmethod
    def insertar_camioneta(marca,color,modelo,velocidad,potencia,plazas,traccion,cerrada):
        respuesta=cochesBD.Camionetas.insertar(marca,color,modelo,velocidad,potencia,plazas,traccion,cerrada)
        if respuesta:
            messagebox.showinfo(message="La accion se ha realizado con exito",title="Agregar camioneta")
        else:
            messagebox.showinfo(message="No se ha podido realizar la accion",title="Ha ocurrido un error",icon="warning")

    @staticmethod
    def mostrar_camioneta():
        registros=cochesBD.Camionetas.consultar()
        if len(registros)>0:
            return registros
        else:
            messagebox.showinfo(message="No existe ningun registro por el momento",title="No hay registros",icon="warning")

    @staticmethod
    def actualizar_camioneta(marca,color,modelo,velocidad,potencia,plazas,traccion,cerrada,id):
        respuesta=cochesBD.Camionetas.actualizar(marca,color,modelo,velocidad,potencia,plazas,traccion,cerrada,id)
        if respuesta:
            messagebox.showinfo(message=f"Se ha cambiado el coche de id: {id} con exito",title="Modificar coche")
        else:
            messagebox.showinfo(message="No se ha podido realizar la accion",title="Ha ocurrido un error",icon="warning")
    
    @staticmethod
    def eliminar_camioneta(id):
        respuesta=cochesBD.Camionetas.eliminar(id)
        if respuesta:
            messagebox.showinfo(message=f"Se ha eliminado la camioneta de id: {id} con exito",title="Eliminar camioneta")
        else:
            messagebox.showinfo(message="No se ha podido realizar la accion",title="Ha ocurrido un error",icon="warning")

    @staticmethod
    def insertar_camion(marca,color,modelo,velocidad,potencia,plazas,eje,capacidadcarga):
        respuesta=cochesBD.Camiones.insertar(marca,color,modelo,velocidad,potencia,plazas,eje,capacidadcarga)
        if respuesta:
            messagebox.showinfo(message="La accion se ha realizado con exito",title="Agregar camion")
        else:
            messagebox.showinfo(message="No se ha podido realizar la accion",title="Ha ocurrido un error",icon="warning")

    @staticmethod
    def mostrar_camion():
        registros=cochesBD.Camiones.consultar()
        if len(registros)>0:
            return registros
        else:
            messagebox.showinfo(message="No existe ningun registro por el momento",title="No hay registros",icon="warning")

    @staticmethod
    def actualizar_camion(marca,color,modelo,velocidad,potencia,plazas,eje,capacidadcarga,id):
        respuesta=cochesBD.Camiones.actualizar(marca,color,modelo,velocidad,potencia,plazas,eje,capacidadcarga,id)
        if respuesta:
            messagebox.showinfo(message=f"Se ha cambiado el camion de id: {id} con exito",title="Modificar coche")
        else:
            messagebox.showinfo(message="No se ha podido realizar la accion",title="Ha ocurrido un error",icon="warning")
    
    @staticmethod
    def eliminar_camion(id):
        respuesta=cochesBD.Camiones.eliminar(id)
        if respuesta:
            messagebox.showinfo(message=f"Se ha eliminado el camion de id: {id} con exito",title="Eliminar camion")
        else:
            messagebox.showinfo(message="No se ha podido realizar la accion",title="Ha ocurrido un error",icon="warning")


    @staticmethod
    def buscarId_eliminar(ventana,opid,tipo):
        registro=cochesBD.Autos.consultar()
        for filas in registro:
            if filas[0]==opid:
                if tipo=="coches":
                    interfaz.InterfacesMenu.coches_eliminar(ventana,opid)
                elif tipo=="camionetas":
                    interfaz.InterfacesMenu.camionetas_eliminar(ventana,opid)
                elif tipo=="camiones":
                    interfaz.InterfacesMenu.camiones_eliminar(ventana,opid)
                return
            else:
                confirmacion=False
        if confirmacion==False:
            messagebox.showinfo(message="No se encontro el id en registros",title="Ocurrio un problema")

    @staticmethod
    def buscarId_modificar(ventana,opid,tipo):
        registro=cochesBD.Autos.consultar()
        for filas in registro:
            if filas[0]==opid:
                if tipo=="coches":
                    interfaz.InterfacesMenu.coches_cambiar(ventana,opid)
                elif tipo=="camionetas":
                    interfaz.InterfacesMenu.camionetas_cambiar(ventana,opid)
                elif tipo=="camiones":
                    interfaz.InterfacesMenu.camiones_cambiar(ventana,opid)
                return
            else:
                confirmacion=False
        if confirmacion==False:
            messagebox.showinfo(message="No se encontro el id en registros",title="Ocurrio un problema")