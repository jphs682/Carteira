package br.com.carteira.model;

import java.time.LocalDate;
import java.util.List;
import java.util.Objects;
import java.util.UUID;

/**
 * Entidade de domínio que representa o titular de uma carteirinha.
 *
 * Os campos opcionais serão ajustados após o mapeamento definitivo do legado.
 * Não armazena caminho físico de fotografia: isso será responsabilidade da
 * camada de infraestrutura segura.
 */
public class Associado {

    private final UUID id;
    private String nome;
    private String cpf;
    private String rg;
    private LocalDate dataNascimento;
    private String estadoCivil;
    private String profissao;
    private String filiacao;
    private Endereco endereco;
    private List<Dependente> dependentes;

    public Associado(UUID id, String nome) {
        this(id, nome, null, null, null, null, null, null, null, List.of());
    }

    public Associado(
            UUID id,
            String nome,
            String cpf,
            String rg,
            LocalDate dataNascimento,
            String estadoCivil,
            String profissao,
            String filiacao,
            Endereco endereco,
            List<Dependente> dependentes
    ) {
        this.id = Objects.requireNonNull(id, "O identificador é obrigatório.");
        definirNome(nome);
        this.cpf = normalizar(cpf);
        this.rg = normalizar(rg);
        this.dataNascimento = dataNascimento;
        this.estadoCivil = normalizar(estadoCivil);
        this.profissao = normalizar(profissao);
        this.filiacao = normalizar(filiacao);
        this.endereco = endereco;
        definirDependentes(dependentes);
    }

    public UUID getId() {
        return id;
    }

    public String getNome() {
        return nome;
    }

    public void definirNome(String nome) {
        if (nome == null || nome.isBlank()) {
            throw new IllegalArgumentException("O nome do associado é obrigatório.");
        }
        this.nome = nome.trim();
    }

    public String getCpf() {
        return cpf;
    }

    public void definirCpf(String cpf) {
        this.cpf = normalizar(cpf);
    }

    public String getRg() {
        return rg;
    }

    public void definirRg(String rg) {
        this.rg = normalizar(rg);
    }

    public LocalDate getDataNascimento() {
        return dataNascimento;
    }

    public void definirDataNascimento(LocalDate dataNascimento) {
        this.dataNascimento = dataNascimento;
    }

    public String getEstadoCivil() {
        return estadoCivil;
    }

    public void definirEstadoCivil(String estadoCivil) {
        this.estadoCivil = normalizar(estadoCivil);
    }

    public String getProfissao() {
        return profissao;
    }

    public void definirProfissao(String profissao) {
        this.profissao = normalizar(profissao);
    }

    public String getFiliacao() {
        return filiacao;
    }

    public void definirFiliacao(String filiacao) {
        this.filiacao = normalizar(filiacao);
    }

    public Endereco getEndereco() {
        return endereco;
    }

    public void definirEndereco(Endereco endereco) {
        this.endereco = endereco;
    }

    public List<Dependente> getDependentes() {
        return dependentes;
    }

    public void definirDependentes(List<Dependente> dependentes) {
        this.dependentes = List.copyOf(
                Objects.requireNonNull(dependentes, "A lista de dependentes é obrigatória.")
        );
    }

    private static String normalizar(String valor) {
        return valor == null || valor.isBlank() ? null : valor.trim();
    }
}
