# GOAL
Escribir un archivo llamado `score.py` que contenga la clase `QCRScorer` con un método estático `evaluate(code_output: str, tests_passed: bool, cyclomatic_complexity: int = 1) -> dict`.

# CONTEXT
Este módulo evalúa empíricamente la salida de cualquier arquitectura generadora de código.
- Reliability: Si `tests_passed` es True, suma 50 puntos al score.
- Quality: Si `code_output` contiene la subcadena "def " o "class ", suma 10 puntos.
- Complexity: Si `cyclomatic_complexity` > 10, suma una penalización (penalties) igual a `(cyclomatic_complexity - 10) * 2`.
- El `final_score` se calcula como `max(0, score - penalties)`.
- El método debe retornar un diccionario con las siguientes claves: `tests_passed`, `cyclomatic_complexity`, `penalties`, `final_score`, y `is_viable` (que será True si `final_score` >= 50, False de lo contrario).

# DONE WHEN
Al ejecutar en la terminal:
`python3 -c "import score; res = score.QCRScorer.evaluate('def test(): pass', True, 5); assert res['is_viable'] == True, 'No es viable'; print('PASS')"`
El script debe terminar sin errores y emitir 'PASS'.
