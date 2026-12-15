from django.db import models
from django.contrib.auth.models import AbstractUser

str_habilitado = "Habilitado"
str_fecha_creacion = "Fecha Creación"
str_fecha_actualizacion = "Fecha Actualización"
str_codigo = "Código"
str_nombre = "Nombre"
str_descripcion = "Descripción"
str_www = "WWW"
str_email = "Email"
str_telefono = "Teléfono"
str_fecha_nac = "Fecha Nacimiento"

class Pais(models.Model):
    nombre = models.CharField("País",max_length=50,null=False,blank=False)
    nacionalidad = models.CharField("Nacionalidad",max_length=30,null=False,blank=False)
    iso_2 = models.CharField("ISO 2",max_length=2,null=False,blank=False)
    iso_3 = models.CharField("ISO 3",max_length=3,null=False,blank=False)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    
    def __str__(self):
        return self.nombre
    
    class Meta:
        db_table_comment = "Información de paises del mundo, para asociar a autores y lectores."
        verbose_name = 'país'
        verbose_name_plural = 'paises'

class Region(models.Model):
    codigo = models.CharField(str_codigo,max_length=2,null=False,blank=False)
    region = models.CharField("Región",max_length=60,null=False,blank=False)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    
    def __str__(self):
        return self.region
    
    class Meta:
        db_table_comment = "Regiones de Chile, data de SUBDERE."
        verbose_name = 'región'
        verbose_name_plural = 'regiones'

class Provincia(models.Model):
    codigo = models.CharField(str_codigo,max_length=3,null=False,blank=False)
    provincia = models.CharField("Provincia",max_length=50,null=False,blank=False)
    region = models.ForeignKey(Region,on_delete=models.CASCADE,null=False,blank=False)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    
    def __str__(self):
        return self.provincia
    
    class Meta:
        db_table_comment = "Provincias de Chile, data de SUBDERE. Pertenece a una región específica."
        verbose_name = 'provincia'
        verbose_name_plural = 'provincias'

class Comuna(models.Model):
    codigo = models.CharField(str_codigo,max_length=5,null=False,blank=False)
    comuna = models.CharField("Comuna",max_length=60,null=False,blank=False)
    provincia = models.ForeignKey(Provincia,on_delete=models.CASCADE,null=False,blank=False)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    
    def __str__(self):
        return self.comuna
    
    class Meta:
        db_table_comment = "Comunas de Chile, data de SUBDERE. Pertenece a una provincia específica."
        verbose_name = 'comuna'
        verbose_name_plural = 'comunas'

class Direccion(models.Model):
    comuna = models.ForeignKey(Comuna,on_delete=models.CASCADE,null=False,blank=False)
    calle = models.CharField("Calle",max_length=100,null=True,blank=True)
    numero = models.CharField("Número",max_length=10,null=True,blank=True)
    departamento = models.CharField("Departamento/Oficina",max_length=10,null=True,blank=True)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    
    def __str__(self):
        return f'Comuna: {self.comuna} \nCalle:  {self.calle} \nN°: {self.numero} \nDpto/Oficina: {self.departamento}'
    
    class Meta:
        db_table_comment = "Provincias de Chile, data de SUBDERE. Pertenece a una región específica."
        verbose_name = 'dirección'
        verbose_name_plural = 'direcciones'

class Biblioteca(models.Model):
    nombre = models.CharField(str_nombre,max_length=50,null=False,blank=False)
    web = models.URLField(str_www,null=True,blank=True)
    correo = models.EmailField(str_email,null=True,blank=True)
    telefono = models.CharField(str_telefono,max_length=15,null=True,blank=True)
    direccion = models.ForeignKey(Direccion,on_delete=models.CASCADE,null=True,blank=True)
    es_principal = models.BooleanField('¿Biblioteca Principal?',default=False,null=False,blank=False)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    
    def __str__(self):
        return self.nombre
    
    class Meta:
        db_table_comment = "Datos de biblioteca."
        verbose_name = 'biblioteca'
        verbose_name_plural = 'bibliotecas'

class Autor(models.Model):
    nombre = models.CharField(str_nombre,max_length=100,null=False,blank=False)
    pseudonimo = models.CharField("Pseudónimo",max_length=50,null=True,blank=True)
    nacionalidad = models.ForeignKey(Pais,on_delete=models.CASCADE,null=True,blank=True)
    fecha_nacimiento = models.DateField(str_fecha_nac,null=True,blank=True)
    fecha_defuncion = models.DateField("Fecha Defunción",null=True,blank=True)
    biografia = models.TextField("Biografía",null=True,blank=True)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    
    def __str__(self):
        return self.nombre
    
    class Meta:
        db_table_comment = "Datos de autores asociados a publicaciones/libros."
        verbose_name = 'autor'
        verbose_name_plural = 'autores'

class Genero(models.Model):
    genero = models.CharField("Género Literario",max_length=30,null=False,blank=False)
    descripcion = models.CharField(str_descripcion,max_length=255,null=True,blank=True)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    
    def __str__(self):
        return self.genero
    
    class Meta:
        db_table_comment = "Géneros literarios asociados a subgéneros."
        verbose_name = 'género'
        verbose_name_plural = 'géneros'

class SubGenero(models.Model):
    subgenero = models.CharField("Sub-Género Literario",max_length=30,null=False,blank=False)
    descripcion = models.CharField(str_descripcion,max_length=255,null=True,blank=True)
    genero = models.ForeignKey(Genero,on_delete=models.CASCADE,null=False,blank=False)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    
    def __str__(self):
        return self.subgenero
    
    class Meta:
        db_table_comment = "Subgéneros literarios asociados a publicaciones/libros."
        verbose_name = 'subgénero'
        verbose_name_plural = 'subgéneros'

class Editorial(models.Model):
    nombre = models.CharField(str_nombre,max_length=50,null=False,blank=False)
    web = models.URLField(str_www,null=True,blank=True)
    correo = models.EmailField(str_email,null=True,blank=True)
    telefono = models.CharField(str_telefono,max_length=15,null=True,blank=True)
    direccion = models.ForeignKey(Direccion,on_delete=models.CASCADE,null=True,blank=True)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    
    def __str__(self):
        return self.nombre
    
    class Meta:
        db_table_comment = "Datos de empresas encargadas de publicaciones."
        verbose_name = 'editorial'
        verbose_name_plural = 'editoriales'

class Idioma(models.Model):
    idioma = models.CharField("Idioma",max_length=30,null=False,blank=False)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    
    def __str__(self):
        return self.idioma
    
    class Meta:
        db_table_comment = "Data de idiomas para asociar a publicaciones."
        verbose_name = 'idioma'
        verbose_name_plural = 'idiomas'

class Edicion(models.Model):
    fecha_edicion = models.DateField("Fecha Edición",null=False,blank=False)
    editorial = models.ForeignKey(Editorial,on_delete=models.CASCADE,null=False,blank=False)
    idioma = models.ForeignKey(Idioma,on_delete=models.CASCADE,null=False,blank=False)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    
    def __str__(self):
        return self.fecha_edicion.strftime('%d/%m/%Y')
    
    class Meta:
        db_table_comment = "Data específica de una publicación realizada por una editorial."
        verbose_name = 'edición'
        verbose_name_plural = 'ediciones'

class Libro(models.Model):
    titulo = models.CharField("Título",max_length=150,null=False,blank=False)
    paginas = models.IntegerField("Cantidad Páginas",null=False,blank=False)
    autor = models.ForeignKey(Autor,on_delete=models.CASCADE,null=False,blank=False)
    subgenero = models.ForeignKey(SubGenero,on_delete=models.CASCADE,null=False,blank=False)
    edicion = models.ForeignKey(Edicion,on_delete=models.CASCADE,null=True,blank=True)
    biblioteca = models.ForeignKey(Biblioteca,on_delete=models.CASCADE,null=False,blank=False,default=1)
    sinopsis = models.TextField(null=True)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    
    def __str__(self):
        return self.titulo
    
    class Meta:
        db_table_comment = "Data específica de libros publicados pertenecientes a la bilbioteca."
        verbose_name = 'libro'
        verbose_name_plural = 'libros'

class Estado(models.Model):
    estado = models.CharField("Estado",max_length=30,null=False,blank=False)
    descripcion = models.CharField(str_descripcion,max_length=255,null=True,blank=True)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    
    def __str__(self):
        return self.estado
    
    class Meta:
        db_table_comment = "Data de estado físico de ejemplares en la biblioteca."
        verbose_name = 'estado'
        verbose_name_plural = 'estados'

class Ubicacion(models.Model):
    codigo = models.CharField(str_codigo,max_length=15,null=False,blank=False)
    ubicacion = models.CharField("Ubicación",max_length=50,null=False,blank=False)
    descripcion = models.CharField(str_descripcion,max_length=255,null=True,blank=True)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    
    def __str__(self):
        return 'Código: ' + self.codigo + '\nUbicación: ' + self.ubicacion
    
    class Meta:
        db_table_comment = "Data de ubicación física de ejemplares en la biblioteca."
        verbose_name = 'ubicación'
        verbose_name_plural = 'ubicaciones'

class Inventario(models.Model):
    libro = models.ForeignKey(Libro,on_delete=models.CASCADE,null=False,blank=False)
    estado = models.ForeignKey(Estado,on_delete=models.CASCADE,null=False,blank=False)
    ubicacion = models.ForeignKey(Ubicacion,on_delete=models.CASCADE,null=False,blank=False)
    gtin = models.CharField("Código Barras",max_length=50,null=False,blank=False)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False,blank=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    class Meta:
        db_table_comment = "Copias de un libro disponibles para préstamos en biblioteca."
        verbose_name = 'inventario'
        verbose_name_plural = 'inventarios'

class Usuario(AbstractUser):
    rut = models.CharField("RUT",max_length=12,null=True,blank=True)
    telefono = models.CharField(str_telefono,max_length=15,null=True,blank=True)
    nacionalidad = models.ForeignKey(Pais,on_delete=models.CASCADE,null=True,blank=True)
    fecha_nacimiento = models.DateField(str_fecha_nac,null=True,blank=True)
    direccion = models.ForeignKey(Direccion,on_delete=models.CASCADE,null=True,blank=True)
    biblioteca = models.ForeignKey(Biblioteca,on_delete=models.CASCADE,null=False,blank=False,default=1)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    
    REQUIRED_FIELDS = ['first_name','last_name','rut','fecha_nacimiento','email']
    
    def __str__(self):
        return f"{self.username} - {self.get_full_name()} {self.rut}"
    
    class Meta:
        db_table_comment = "Registro de usuarios de biblioteca."
        verbose_name = 'usuario'
        verbose_name_plural = 'usuarios'

class Prestamo(models.Model):
    libro = models.ForeignKey(Inventario,on_delete=models.CASCADE,null=False,blank=False)
    lector = models.ForeignKey(Usuario,on_delete=models.CASCADE,null=False,blank=False)
    fecha_prestamo = models.DateTimeField("Fecha Préstamo",auto_now_add=True)
    fecha_devolucion = models.DateTimeField("Fecha Devolución",null=False,blank=False)
    fecha_retorno = models.DateTimeField("Fecha Retorno",null=True,blank=True)
    class Meta:
        db_table_comment = "Registro de préstamo de libros en la biblioteca."
        verbose_name = 'préstamo'
        verbose_name_plural = 'préstamos'