package br.com.carteira.app;

import javafx.application.Application;
import javafx.fxml.FXMLLoader;
import javafx.scene.Scene;
import javafx.stage.Stage;

import java.io.IOException;
import java.util.Objects;

/**
 * Ponto de entrada da aplicação desktop Carteira.
 */
public class CarteiraApplication extends Application {

    @Override
    public void start(Stage stage) throws IOException {
        FXMLLoader loader = new FXMLLoader(
                Objects.requireNonNull(
                        getClass().getResource("/views/principal-view.fxml"),
                        "Tela principal não encontrada."
                )
        );

        Scene scene = new Scene(loader.load(), 900, 600);
        stage.setTitle("Carteira — Gerador de carteirinhas");
        stage.setMinWidth(720);
        stage.setMinHeight(480);
        stage.setScene(scene);
        stage.show();
    }

    public static void main(String[] args) {
        launch(args);
    }
}
