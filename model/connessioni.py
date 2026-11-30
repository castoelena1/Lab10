from dataclasses import dataclass
from model.filiale import Filiale

@dataclass
class Connessioni:
    f1 : Filiale
    f2 : Filiale
    importo_totale : float
    n_bonifici : int

    def get_importo_medio(self):
        return float(self.importo_totale / self.n_bonifici) if self.importo_totale > 0 else 0.0