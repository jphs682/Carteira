package br.com.carteira.repository;

import br.com.carteira.model.Associado;

import java.util.List;
import java.util.Optional;
import java.util.UUID;

/**
 * Contrato de persistência de associados.
 *
 * A implementação concreta será escolhida na etapa de persistência, depois
 * da prova de conceito do banco criptografado. Esta interface não depende
 * de SQLite nem de qualquer driver.
 */
public interface AssociadoRepository {

    Optional<Associado> buscarPorId(UUID id);

    List<Associado> listarTodos();

    void salvar(Associado associado);

    void excluir(UUID id);

    boolean existeCpf(String cpf);
}
