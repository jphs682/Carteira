package br.com.carteira.service;

import br.com.carteira.model.Associado;
import br.com.carteira.repository.AssociadoRepository;

import java.util.List;
import java.util.Objects;
import java.util.UUID;

/**
 * Serviço inicial de aplicação para operações com associados.
 *
 * Não contém SQL nem depende de implementação concreta de banco de dados.
 */
public class AssociadoService {

    private final AssociadoRepository repository;

    public AssociadoService(AssociadoRepository repository) {
        this.repository = Objects.requireNonNull(repository);
    }

    public void cadastrar(Associado associado) {
        Objects.requireNonNull(associado, "O associado é obrigatório.");

        if (repository.buscarPorId(associado.getId()).isPresent()) {
            throw new IllegalArgumentException("Já existe associado com este identificador.");
        }

        if (associado.getCpf() != null && repository.existeCpf(associado.getCpf())) {
            throw new IllegalArgumentException("Já existe associado com este CPF.");
        }

        repository.salvar(associado);
    }

    public Associado buscarPorId(UUID id) {
        Objects.requireNonNull(id, "O identificador é obrigatório.");
        return repository.buscarPorId(id)
                .orElseThrow(() -> new IllegalArgumentException("Associado não encontrado."));
    }

    public List<Associado> listarTodos() {
        return List.copyOf(repository.listarTodos());
    }
}
