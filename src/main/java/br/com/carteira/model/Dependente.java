package br.com.carteira.model;

import java.time.LocalDate;
import java.util.Objects;
import java.util.UUID;

/**
 * Representa um dependente vinculado a um associado.
 */
public record Dependente(
        UUID id,
        String nome,
        String parentesco,
        LocalDate dataNascimento
) {
    public Dependente {
        Objects.requireNonNull(id, "O identificador do dependente é obrigatório.");
        if (nome == null || nome.isBlank()) {
            throw new IllegalArgumentException("O nome do dependente é obrigatório.");
        }
        nome = nome.trim();
        parentesco = parentesco == null || parentesco.isBlank()
                ? null
                : parentesco.trim();
    }
}
