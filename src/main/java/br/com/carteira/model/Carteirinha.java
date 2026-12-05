package br.com.carteira.model;

import java.time.LocalDateTime;
import java.util.Objects;
import java.util.UUID;

/**
 * Registro de uma emissão. A geração do PDF será implementada em etapa própria.
 */
public record Carteirinha(
        UUID id,
        UUID associadoId,
        LocalDateTime emitidaEm,
        Status status
) {
    public Carteirinha {
        Objects.requireNonNull(id, "O identificador da emissão é obrigatório.");
        Objects.requireNonNull(associadoId, "O associado é obrigatório.");
        Objects.requireNonNull(emitidaEm, "A data da emissão é obrigatória.");
        Objects.requireNonNull(status, "O status da emissão é obrigatório.");
    }

    public enum Status {
        SOLICITADA,
        CONCLUIDA,
        FALHOU
    }
}
