package br.com.carteira.model;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class EnderecoTest {

    @Test
    void deveNormalizarCamposEmBranco() {
        Endereco endereco = new Endereco(" Rua A ", " 10 ", " ", " Centro ",
                " Recife ", " PE ", " 50000-000 ");

        assertEquals("Rua A", endereco.logradouro());
        assertEquals("10", endereco.numero());
        assertNull(endereco.complemento());
        assertEquals("Centro", endereco.bairro());
        assertEquals("PE", endereco.uf());
    }

    @Test
    void deveRejeitarUfComTamanhoInvalido() {
        assertThrows(
                IllegalArgumentException.class,
                () -> new Endereco(null, null, null, null, null, "Pernambuco", null)
        );
    }
}
