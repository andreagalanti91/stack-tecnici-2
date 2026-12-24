# stack-tecnici-2

Siti statici, uno per cartella, pubblicati con GitHub Pages. Prosegue `stack-tecnici`, che ha raggiunto il limite di spazio.

- `<azienda>/`: il sito generato, con le sue immagini, i filmati e i caratteri. Non si modifica a mano.
- `_generatore/completi/`: gli script che creano i siti. Si lanciano con `python3 _generatore/completi/<azienda>.py` (serve Pillow).
- `_generatore/completi/telaio.py`, `base.css`, `base.js`: parti comuni a tutti i siti. Chi le cambia rigenera e controlla tutti i siti.
- `shared/js/moto.js`: decide se le animazioni partono o se mostrare la versione ferma, sui dispositivi vecchi.

Ogni lavoro aggiunge solo le proprie cartelle e i propri script, e riusa le parti comuni che trova. Fonti, filmati e dati da confermare stanno nel file `.md` accanto allo script.
