# release-interest-comparison-window

## Français

Comparer les signaux GitHub sur les seules journées communes.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m release_interest_comparison_window examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Comparer les signaux GitHub sur les seules journées communes

### Limites

Diagnostic local sur données fournies et bornées.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Compare GitHub signals across shared observation days.

Synthetic data; no network access or secret required.

```sh
python -m release_interest_comparison_window examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Compare GitHub signals across shared observation days

### Limits

Local diagnostic on bounded supplied data.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Comparar señales de GitHub en días de observación comunes.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m release_interest_comparison_window examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Comparar señales de GitHub en días de observación comunes

### Límites

Diagnóstico local con datos proporcionados y acotados.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://docs.github.com/en/rest/metrics/traffic
