package br.com.carteira.controller;

import javafx.fxml.FXML;
import javafx.scene.control.Label;

/**
 * Controlador inicial. Regras de negócio devem permanecer nos serviços,
 * não neste controlador JavaFX.
 */
public class PrincipalController {

    @FXML
    private Label statusLabel;

    @FXML
    private void initialize() {
        statusLabel.setText("Fundação JavaFX iniciada. Nenhum dado real foi carregado.");
    }
}
