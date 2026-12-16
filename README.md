# jupyterlab-r

The JupyterLab extensions of [r-jupyter](https://github.com/r-jupyter), in one
package. They extend R in the [xeus-r](https://github.com/jupyter-xeus/xeus-r)
kernel.

```sh
pip install jupyterlab-r
```

Install it where JupyterLab runs. That is often a different environment from
the kernel's, and the extensions do nothing in the kernel's environment.

| Extension | What it does | R package |
| --- | --- | --- |
| [jupyterlab-frontend-capabilities](https://github.com/r-jupyter/jupyterlab-frontend-capabilities) | Tells the kernel which extensions are installed | [hera](https://github.com/r-jupyter/hera) |
| [jupyterlab-r-errors](https://github.com/r-jupyter/jupyterlab-r-errors) | R errors as panels, with their backtrace | none: in xeus-r |
| [jupyterlab-r-notifications](https://github.com/r-jupyter/jupyterlab-r-notifications) | Notifications from R | [jupyter.notifications](https://github.com/r-jupyter/jupyter.notifications) |
| [jupyterlab-r-statusbar](https://github.com/r-jupyter/jupyterlab-r-statusbar) | Items in the status bar from R | [jupyter.statusbar](https://github.com/r-jupyter/jupyter.statusbar) |

Two more join them once their R packages implement their new designs:

- [jupyterlab-r-htmlwidget](https://github.com/r-jupyter/jupyterlab-r-htmlwidget),
  for existing htmlwidgets, live and interactive
  ([r-jupyter/roadmap#14](https://github.com/r-jupyter/roadmap/issues/14));
- ipywidgets' own frontend, for Jupyter widgets from R with jupyter.widgets
  ([r-jupyter/roadmap#13](https://github.com/r-jupyter/roadmap/issues/13)).

The R side is the R package [jupyter](https://github.com/r-jupyter/jupyter),
where the kernel runs:

```r
pak::pak("r-jupyter/jupyter")
library(jupyter)
jupyter_sitrep()
```

`jupyter_sitrep()` says which features work in the notebook, and how to install
what is missing on either side.

## In one environment

With [pixi](https://pixi.sh), once the packages are on conda-forge:

```sh
pixi add jupyterlab jupyterlab-r xeus-r r-jupyter
```

## Status

None of these packages is released yet: they need the xeus-r kernel 1.0.0 or
later. To try them from their main branches, see
[r-jupyter/preview](https://github.com/r-jupyter/preview).

The design is in
[r-jupyter/roadmap#15](https://github.com/r-jupyter/roadmap/issues/15).
