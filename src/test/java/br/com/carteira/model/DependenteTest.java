package br.com.carteira.model;

import org.junit.jupiter.api.Test;

import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

class DependenteTest {

    @Test
    void deveRejeitarNomeAusente() {
        assertThrows(
                IllegalArgumentException.class,
                () -> new Dependente(UUID.randomUUID(), " ", "Filho", null)
        );
    }
}
