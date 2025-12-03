from tkinter import *
from tkinter import messagebox
class InterfacesMenu():
    def __init__(self,ventana):
        ventana.geometry("800x600")
        ventana.title("Coches system")
        self.menu_principal(ventana)

    def borrarPantalla(self,ventana):
        for widget in ventana.winfo_children():
            widget.destroy()

    def menu_principal(self,ventana):
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text="Menu principal")
        lblTitulo.pack(pady=5)
        btnCoches=Button(ventana,text="1.-Coches",command=lambda : self.menu_acciones(ventana,"coches"))
        btnCoches.pack(pady=5)
        btnCamiones=Button(ventana,text="2.-Camiones",command=lambda: self.menu_acciones(ventana,"camiones"))
        btnCamiones.pack(pady=5)
        btnCamionetas=Button(ventana,text="3.-Camionetas",command=lambda: self.menu_acciones(ventana,"camionetas"))
        btnCamionetas.pack(pady=5)
        btnSalir=Button(ventana,text="4.-Salir",command=ventana.quit)
        btnSalir.pack(pady=5)

    def menu_acciones(self,ventana,vehiculo):
        global tipo
        tipo=vehiculo
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text=f"Menu de {tipo}")
        lblTitulo.pack(pady=5)
        btnAgregar=Button(ventana,text="1.-Agregar",command=lambda: self.agregar_vehiculo(ventana,tipo))
        btnAgregar.pack(pady=5)
        btnMostrar=Button(ventana,text="2.-Mostrar",command=lambda: self.mostrar_vehiculo(ventana,tipo))
        btnMostrar.pack(pady=5)
        btnCambiar=Button(ventana,text="3.-Cambiar",command=lambda: self.cambiar_vehiculo(ventana,tipo))
        btnCambiar.pack(pady=5)
        btnEliminar=Button(ventana,text="4.-Eliminar",command=lambda: self.eliminar_vehiculo(ventana,tipo))
        btnEliminar.pack(pady=5)
        btnSalir=Button(ventana,text="5.-Volver",command=lambda: self.menu_principal(ventana))
        btnSalir.pack(pady=5)

    def agregar_vehiculo(self,ventana,tipo):
        if tipo == "coches":
            self.coches_agregar(ventana)
        elif tipo == "camiones":
            self.camiones_agregar(ventana)
        elif tipo == "camionetas":
            self.camionetas_agregar(ventana)

    def mostrar_vehiculo(self,ventana,tipo):
        if tipo == "coches":
            self.coches_mostrar(ventana)
        elif tipo == "camiones":
            self.camiones_mostrar(ventana)
        elif tipo == "camionetas":
            self.camionetas_mostrar(ventana)

    def cambiar_vehiculo(self,ventana,tipo):
        if tipo == "coches":
            self.coches_cambiar(ventana)
        elif tipo == "camiones":
            self.camiones_cambiar(ventana)
        elif tipo == "camionetas":
            self.camionetas_cambiar(ventana)

    def eliminar_vehiculo(self,ventana,tipo):
        if tipo == "coches":
            self.coches_eliminar(ventana)
        elif tipo == "camiones":
            self.camiones_eliminar(ventana)
        elif tipo == "camionetas":
            self.camionetas_eliminar(ventana)


#Parte de coche
    def coches_agregar(self,ventana):
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text="Agregar coches")
        lblTitulo.pack(pady=5)
        lblMarca=Label(ventana,text="Inserte la marca")
        lblMarca.pack()
        txtMarca=Entry(ventana)
        txtMarca.pack(pady=5)

        lblColor=Label(ventana,text="Inserte el color")
        lblColor.pack()
        txtColor=Entry(ventana)
        txtColor.pack(pady=5)

        lblModelo=Label(ventana,text="Inserte el modelo")
        lblModelo.pack()
        txtModelo=Entry(ventana)
        txtModelo.pack(pady=5)

        lblVelocidad=Label(ventana,text="Inserte la velocidad")
        lblVelocidad.pack()
        txtVelocidad=Entry(ventana)
        txtVelocidad.pack(pady=5)

        lblPotencia=Label(ventana,text="Inserte la potencia")
        lblPotencia.pack()
        txtPotencia=Entry(ventana)
        txtPotencia.pack(pady=5)

        lblPlazas=Label(ventana,text="Inserte las plazas")
        lblPlazas.pack()
        txtPlazas=Entry(ventana)
        txtPlazas.pack(pady=5)

        btnAgregar=Button(ventana,text="Agregar",command= lambda: "")
        btnAgregar.pack(pady=5)
        btnVolver=Button(ventana,text="Volver",command= lambda: self.menu_acciones(ventana,tipo))
        btnVolver.pack(pady=5)

    def coches_mostrar(self,ventana):
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text="Coches agregados")
        lblTitulo.pack(pady=5)
        filas=""
        registros=[("1","Subaru","Azul","2020","160","400","4"),("2","Amg","Rojo","2021","250","400","2")]
        if len(registros)>0:
            num_autos=1
            for fila in registros:
                filas=filas+f"\nAuto #{num_autos} con ID: {fila[0]} \nMarca: {fila[1]} Color: {fila[2]} Modelo: {fila[3]} Velocidad: {fila[4]} Potencia: {fila[5]} Plazas: {fila[6]}"
                num_autos+=1
        else:
            messagebox.showinfo(message="No existen coches en el sistema")

        lblNote=Label(ventana,text=filas)
        lblNote.pack(pady=5)
        btnVolver=Button(ventana,text="Volver",command=lambda: self.menu_acciones(ventana,tipo))
        btnVolver.pack(pady=5)

    def coches_cambiar(self,ventana):
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text="Cambiar coche")
        lblTitulo.pack(pady=5)

        lblId=Label(ventana,text="Ingrese el id")
        lblId.pack(pady=5)
        txtId=Entry(ventana)
        txtId.pack()

        lblMarca=Label(ventana,text="Inserte la marca")
        lblMarca.pack()
        txtMarca=Entry(ventana)
        txtMarca.pack(pady=5)

        lblColor=Label(ventana,text="Inserte el color")
        lblColor.pack()
        txtColor=Entry(ventana)
        txtColor.pack(pady=5)

        lblModelo=Label(ventana,text="Inserte el modelo")
        lblModelo.pack()
        txtModelo=Entry(ventana)
        txtModelo.pack(pady=5)

        lblVelocidad=Label(ventana,text="Inserte la velocidad")
        lblVelocidad.pack()
        txtVelocidad=Entry(ventana)
        txtVelocidad.pack(pady=5)

        lblPotencia=Label(ventana,text="Inserte la potencia")
        lblPotencia.pack()
        txtPotencia=Entry(ventana)
        txtPotencia.pack(pady=5)

        lblPlazas=Label(ventana,text="Inserte las plazas")
        lblPlazas.pack()
        txtPlazas=Entry(ventana)
        txtPlazas.pack(pady=5)

        btnGuardar=Button(ventana,text="Guardar",command= lambda: "")
        btnGuardar.pack(pady=5)
        btnVolver=Button(ventana,text="Volver",command= lambda: self.menu_acciones(ventana,tipo))
        btnVolver.pack(pady=5)

    def coches_eliminar(self,ventana):
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text="Eliminar un coche")
        lblTitulo.pack(pady=5)
        lblId=Label(ventana,text="Ingrese el id")
        lblId.pack(pady=5)
        txtId=Entry(ventana)
        txtId.pack()
        btnEliminar=Button(ventana,text="Eliminar",command= lambda:"")
        btnEliminar.pack(pady=5)
        btnVolver=Button(ventana,text="Volver",command= lambda: self.menu_acciones(ventana,tipo))
        btnVolver.pack(pady=5)

    #Parte de camionetas
    def camionetas_agregar(self,ventana):
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text="Agregar camionetas")
        lblTitulo.pack(pady=5)
        lblMarca=Label(ventana,text="Inserte la marca")
        lblMarca.pack()
        txtMarca=Entry(ventana)
        txtMarca.pack(pady=5)

        lblColor=Label(ventana,text="Inserte el color")
        lblColor.pack()
        txtColor=Entry(ventana)
        txtColor.pack(pady=5)

        lblModelo=Label(ventana,text="Inserte el modelo")
        lblModelo.pack()
        txtModelo=Entry(ventana)
        txtModelo.pack(pady=5)

        lblVelocidad=Label(ventana,text="Inserte la velocidad")
        lblVelocidad.pack()
        txtVelocidad=Entry(ventana)
        txtVelocidad.pack(pady=5)

        lblCaballaje=Label(ventana,text="Inserte el caballaje")
        lblCaballaje.pack()
        txtCaballaje=Entry(ventana)
        txtCaballaje.pack(pady=5)

        lblPlazas=Label(ventana,text="Inserte las plazas")
        lblPlazas.pack()
        txtPlazas=Entry(ventana)
        txtPlazas.pack(pady=5)

        lblEje=Label(ventana,text="Inserte el eje")
        lblEje.pack()
        txtEje=Entry(ventana)
        txtEje.pack(pady=5)

        lblCapacidadCarga=Label(ventana,text="Inserte la capacidad de carga")
        lblCapacidadCarga.pack()
        txtCapacidadCarga=Entry(ventana)
        txtCapacidadCarga.pack(pady=5)

        btnAgregar=Button(ventana,text="Agregar",command= lambda: "")
        btnAgregar.pack(pady=5)
        btnVolver=Button(ventana,text="Volver",command= lambda: self.menu_acciones(ventana,tipo))
        btnVolver.pack(pady=5)

    def camionetas_mostrar(self,ventana):
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text="Camionetas agregadas")
        lblTitulo.pack(pady=5)
        filas=""
        registros=[("1","Ford","Negro","2020","180","300","4","2","5000"),("2","Chevrolet","Blanco","2021","200","350","4","2","6000")]
        if len(registros)>0:
            num_vehiculos=1
            for fila in registros:
                filas=filas+f"\nCamioneta #{num_vehiculos} con ID: {fila[0]} \nMarca: {fila[1]} Color: {fila[2]} Modelo: {fila[3]} Velocidad: {fila[4]} Caballaje: {fila[5]} Plazas: {fila[6]} Eje: {fila[7]} Capacidad de Carga: {fila[8]}"
                num_vehiculos+=1
        else:
            messagebox.showinfo(message="No existen camionetas en el sistema")

        lblNote=Label(ventana,text=filas)
        lblNote.pack(pady=5)
        btnVolver=Button(ventana,text="Volver",command=lambda: self.menu_acciones(ventana,tipo))
        btnVolver.pack(pady=5)

    def camionetas_cambiar(self,ventana):
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text="Cambiar camioneta")
        lblTitulo.pack(pady=5)

        lblId=Label(ventana,text="Ingrese el id")
        lblId.pack(pady=5)
        txtId=Entry(ventana)
        txtId.pack()

        lblMarca=Label(ventana,text="Inserte la marca")
        lblMarca.pack()
        txtMarca=Entry(ventana)
        txtMarca.pack(pady=5)

        lblColor=Label(ventana,text="Inserte el color")
        lblColor.pack()
        txtColor=Entry(ventana)
        txtColor.pack(pady=5)

        lblModelo=Label(ventana,text="Inserte el modelo")
        lblModelo.pack()
        txtModelo=Entry(ventana)
        txtModelo.pack(pady=5)

        lblVelocidad=Label(ventana,text="Inserte la velocidad")
        lblVelocidad.pack()
        txtVelocidad=Entry(ventana)
        txtVelocidad.pack(pady=5)

        lblCaballaje=Label(ventana,text="Inserte el caballaje")
        lblCaballaje.pack()
        txtCaballaje=Entry(ventana)
        txtCaballaje.pack(pady=5)

        lblPlazas=Label(ventana,text="Inserte las plazas")
        lblPlazas.pack()
        txtPlazas=Entry(ventana)
        txtPlazas.pack(pady=5)

        lblEje=Label(ventana,text="Inserte el eje")
        lblEje.pack()
        txtEje=Entry(ventana)
        txtEje.pack(pady=5)

        lblCapacidadCarga=Label(ventana,text="Inserte la capacidad de carga")
        lblCapacidadCarga.pack()
        txtCapacidadCarga=Entry(ventana)
        txtCapacidadCarga.pack(pady=5)

        btnGuardar=Button(ventana,text="Guardar",command= lambda: "")
        btnGuardar.pack(pady=5)
        btnVolver=Button(ventana,text="Volver",command= lambda: self.menu_acciones(ventana,tipo))
        btnVolver.pack(pady=5)

    def camionetas_eliminar(self,ventana):
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text="Eliminar una camioneta")
        lblTitulo.pack(pady=5)
        lblId=Label(ventana,text="Ingrese el id")
        lblId.pack(pady=5)
        txtId=Entry(ventana)
        txtId.pack()
        btnEliminar=Button(ventana,text="Eliminar",command= lambda:"")
        btnEliminar.pack(pady=5)
        btnVolver=Button(ventana,text="Volver",command= lambda: self.menu_acciones(ventana,tipo))
        btnVolver.pack(pady=5)

    #parte de camiones
    def camiones_agregar(self,ventana):
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text="Agregar camiones")
        lblTitulo.pack(pady=5)
        lblMarca=Label(ventana,text="Inserte la marca")
        lblMarca.pack()
        txtMarca=Entry(ventana)
        txtMarca.pack(pady=5)

        lblColor=Label(ventana,text="Inserte el color")
        lblColor.pack()
        txtColor=Entry(ventana)
        txtColor.pack(pady=5)

        lblModelo=Label(ventana,text="Inserte el modelo")
        lblModelo.pack()
        txtModelo=Entry(ventana)
        txtModelo.pack(pady=5)

        lblVelocidad=Label(ventana,text="Inserte la velocidad")
        lblVelocidad.pack()
        txtVelocidad=Entry(ventana)
        txtVelocidad.pack(pady=5)

        lblCaballaje=Label(ventana,text="Inserte el caballaje")
        lblCaballaje.pack()
        txtCaballaje=Entry(ventana)
        txtCaballaje.pack(pady=5)

        lblPlazas=Label(ventana,text="Inserte las plazas")
        lblPlazas.pack()
        txtPlazas=Entry(ventana)
        txtPlazas.pack(pady=5)

        lblTraccion=Label(ventana,text="Inserte la tracción")
        lblTraccion.pack()
        txtTraccion=Entry(ventana)
        txtTraccion.pack(pady=5)

        lblCapacidadCarga=Label(ventana,text="Inserte la capacidad de carga")
        lblCapacidadCarga.pack()
        txtCapacidadCarga=Entry(ventana)
        txtCapacidadCarga.pack(pady=5)

        btnAgregar=Button(ventana,text="Agregar",command= lambda: "")
        btnAgregar.pack(pady=5)
        btnVolver=Button(ventana,text="Volver",command= lambda: self.menu_acciones(ventana,tipo))
        btnVolver.pack(pady=5)

    def camiones_mostrar(self,ventana):
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text="Camiones agregados")
        lblTitulo.pack(pady=5)
        filas=""
        registros=[("1","Volvo","Rojo","2019","120","400","2","4x2","20000"),("2","Scania","Azul","2020","130","450","2","6x2","25000")]
        if len(registros)>0:
            num_vehiculos=1
            for fila in registros:
                filas=filas+f"\nCamión #{num_vehiculos} con ID: {fila[0]} \nMarca: {fila[1]} Color: {fila[2]} Modelo: {fila[3]} Velocidad: {fila[4]} Caballaje: {fila[5]} Plazas: {fila[6]} Tracción: {fila[7]} Capacidad de Carga: {fila[8]}"
                num_vehiculos+=1
        else:
            messagebox.showinfo(message="No existen camiones en el sistema")

        lblNote=Label(ventana,text=filas)
        lblNote.pack(pady=5)
        btnVolver=Button(ventana,text="Volver",command=lambda: self.menu_acciones(ventana,tipo))
        btnVolver.pack(pady=5)

    def camiones_cambiar(self,ventana):
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text="Cambiar camión")
        lblTitulo.pack(pady=5)

        lblId=Label(ventana,text="Ingrese el id")
        lblId.pack(pady=5)
        txtId=Entry(ventana)
        txtId.pack()

        lblMarca=Label(ventana,text="Inserte la marca")
        lblMarca.pack()
        txtMarca=Entry(ventana)
        txtMarca.pack(pady=5)

        lblColor=Label(ventana,text="Inserte el color")
        lblColor.pack()
        txtColor=Entry(ventana)
        txtColor.pack(pady=5)

        lblModelo=Label(ventana,text="Inserte el modelo")
        lblModelo.pack()
        txtModelo=Entry(ventana)
        txtModelo.pack(pady=5)

        lblVelocidad=Label(ventana,text="Inserte la velocidad")
        lblVelocidad.pack()
        txtVelocidad=Entry(ventana)
        txtVelocidad.pack(pady=5)

        lblCaballaje=Label(ventana,text="Inserte el caballaje")
        lblCaballaje.pack()
        txtCaballaje=Entry(ventana)
        txtCaballaje.pack(pady=5)

        lblPlazas=Label(ventana,text="Inserte las plazas")
        lblPlazas.pack()
        txtPlazas=Entry(ventana)
        txtPlazas.pack(pady=5)

        lblTraccion=Label(ventana,text="Inserte la tracción")
        lblTraccion.pack()
        txtTraccion=Entry(ventana)
        txtTraccion.pack(pady=5)

        lblCapacidadCarga=Label(ventana,text="Inserte la capacidad de carga")
        lblCapacidadCarga.pack()
        txtCapacidadCarga=Entry(ventana)
        txtCapacidadCarga.pack(pady=5)

        btnGuardar=Button(ventana,text="Guardar",command= lambda: "")
        btnGuardar.pack(pady=5)
        btnVolver=Button(ventana,text="Volver",command= lambda: self.menu_acciones(ventana,tipo))
        btnVolver.pack(pady=5)

    def camiones_eliminar(self,ventana):
        self.borrarPantalla(ventana)
        lblTitulo=Label(ventana,text="Eliminar un camión")
        lblTitulo.pack(pady=5)
        lblId=Label(ventana,text="Ingrese el id")
        lblId.pack(pady=5)
        txtId=Entry(ventana)
        txtId.pack()
        btnEliminar=Button(ventana,text="Eliminar",command= lambda:"")
        btnEliminar.pack(pady=5)
        btnVolver=Button(ventana,text="Volver",command= lambda: self.menu_acciones(ventana,tipo))
        btnVolver.pack(pady=5)
