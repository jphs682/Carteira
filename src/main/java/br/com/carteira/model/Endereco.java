package br.com.carteira.model;

/**
 * Objeto de valor para endereço. A obrigatoriedade dos campos será refinada
 * após a conferência do formato real dos dados legados.
 */
public record Endereco(
        String logradouro,
        String numero,
        String complemento,
        String bairro,
        String municipio,
        String uf,
        String cep
) {
    public Endereco {
        logradouro = normalizar(logradouro);
        numero = normalizar(numero);
        complemento = normalizar(complemento);
        bairro = normalizar(bairro);
        municipio = normalizar(municipio);
        uf = normalizar(uf);
        cep = normalizar(cep);

        if (uf != null && !uf.isBlank() && uf.length() != 2) {
            throw new IllegalArgumentException("A UF deve conter duas letras.");
        }
    }

    private static String normalizar(String valor) {
        return valor == null || valor.isBlank() ? null : valor.trim();
    }
}
