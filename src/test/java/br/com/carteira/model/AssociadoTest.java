package br.com.carteira.model;

import org.junit.jupiter.api.Test;

import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

class AssociadoTest {

    @Test
    void deveCriarAssociadoComNomeNormalizado() {
        Associado associado = new Associado(UUID.randomUUID(), "  Maria da Silva  ");

        assertEquals("Maria da Silva", associado.getNome());
        assertNotNull(associado.getId());
        assertTrue(associado.getDependentes().isEmpty());
    }

    @Test
    void deveImpedirNomeVazio() {
        assertThrows(
                IllegalArgumentException.class,
                () -> new Associado(UUID.randomUUID(), "   ")
        );
    }

    @Test
    void deveManterListaDeDependentesImutavel() {
        Associado associado = new Associado(UUID.randomUUID(), "Maria");
        assertThrows(
                UnsupportedOperationException.class,
                () -> associado.getDependentes().add(
                        new Dependente(UUID.randomUUID(), "João", "Filho", null)
                )
        );
    }
}
