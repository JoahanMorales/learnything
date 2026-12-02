# Temarios fijados por tema (desarrollo)

Desde r2 cada tema con temario usa **el mismo** documento en todas las rondas, para generador y juez: si el temario
cambiara entre rondas, D1 dejaría de ser comparable. Son los que eligió r1 (programas públicos; las fotos reales de T02 y
T07 siguen pendientes del humano en `evals/inputs/`). El texto no se guarda en el repo (es público y ajeno): se baja y
extrae con los comandos de abajo.

| Tema | Documento | Parte que aplica |
|---|---|---|
| T01 | https://dgire.unam.mx/images/planes/lic/16/1108.pdf (UNAM, Cálculo Diferencial e Integral I, clave 1108) | todo el programa |
| T02 | https://www.escom.ipn.mx/docs/oferta/uaISC2020/basesDatos_ISC2020.pdf (ESCOM IPN, Bases de Datos, ISC 2020) | todo el programa |
| T07 | https://www.cch.unam.mx/sites/default/files/Qu%C3%ADmica%20III-IV.pdf (CCH UNAM, Química III–IV) | solo **Química IV** (unidad 1 petróleo y compuestos del carbono, unidad 2 polímeros) |
| T13 | https://suayedpoliticas.unam.mx/portal/planespdf/so/Sociolog%C3%ADa/3/ESTADISTICA_APLICADA_A_LAS_CIENCIAS_SOCIALES_I.pdf (UNAM FCPyS SUAyED, Estadística Aplicada a las Ciencias Sociales I) | todo el programa |

Los demás temas de desarrollo no traen temario: el juez escribe su lista de bloques esenciales (`judge.md`, regla 1).

```bash
curl -sL -A "Mozilla/5.0" -o T07.pdf "<url>" && pdftotext -enc UTF-8 T07.pdf T07.txt
# T07: quedarse desde la línea "QUÍMICA IV" hasta el final
```
