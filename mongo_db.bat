rem 1 respetar estructura para la funcionalidad mongodb, como se encuentra dentro de users/dzelen .
rem 2 Archivo de configuracion , en este caso se encuetra creado y configurado.  \mongod.cfg .
rem 3 Cada vez que inicio el sistema windows, para acceder a mongodb debo de correr este Bat.
rem 4 Cuidado, no cierres la ventana cmd, no es un servicio es un proceso interactivo.

cd C:\Users\dzelen\Mongodb\bin
mongod.exe --config ..\mongod.cfg
pause
