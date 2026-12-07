# Temario fijado de la prueba final (solo T16)

T16 pide como entrada «📷 fotos de una clase» y ese material no existe. Como en r1 con T02 y T07 (`../../syllabi.md`),
se fija un programa público y el mismo documento va al generador y al juez. Este archivo se subió antes de lanzar el
generador de T16. El texto no se guarda en el repo (es público y ajeno): se baja y extrae con el comando de abajo.

| Tema | Documento | Parte que aplica |
|---|---|---|
| T16 | https://www.enesjuriquilla.unam.mx/wp-content/uploads/licenciaturas/tecnologias/4_sem/4_sem_Electromagnetismo.pdf (UNAM, ENES Juriquilla, Licenciatura en Tecnología, asignatura 4.3 Electromagnetismo, 4.º semestre, 6 h por semana) | todo el programa (7 temas: electrostática, corrientes eléctricas, magnetismo, inducción electromagnética, oscilaciones electromagnéticas, circuitos de corriente alterna, ecuaciones de Maxwell) |

```bash
curl -sL -A "Mozilla/5.0" -o T16.pdf "<url>" && pdftotext -enc UTF-8 T16.pdf T16.txt
```

Cómo se eligió (2026-12-05): una sola búsqueda («programa de estudios oficial "Electromagnetismo" licenciatura
universidad pública México temario unidades pdf») y se tomó **el primer resultado**, que es de una universidad pública
mexicana, abrió sin cuenta (HTTP 200, PDF de 211 738 bytes) y lista sus temas y subtemas. No se abrió ningún otro
candidato ni se comparó cuál acomodaba mejor a una ruta. La regla (primer programa público que cargue y liste sus
unidades) la puso la sesión que coordina el método de evaluación, no el dueño directamente.

Desvío declarado: el temario lo eligió esta sesión; la entrada por fotos reales no se prueba.
