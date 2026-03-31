# Regras de estilo e comportamento do projeto

Última atualização: Março 2026

## 1. Formato de escrita e nomenclatura

- Use **camelCase** como padrão principal para:
  - variáveis
  - constantes (exceto quando houver motivo forte para SCREAMING_SNAKE_CASE)
  - funções
  - parâmetros
  - propriedades de objetos

- Nomenclatura de funções e métodos:
  - Preferência forte: nomes **em português** (claro, descritivo e natural)
  - Exemplos bons: `calcularValorTotal`, `buscarProdutosAtivos`, `formatarDataBrasileira`, `validarCpf`
  - Quando o nome em português ficar muito longo (> ~25 caracteres) ou soar forçado → permitido usar termo técnico em inglês
  - Exemplos aceitáveis: `fetchUserProfile`, `debounceInput`, `generatePdfReport`, `parseJwtToken`

- Evite abreviações desnecessárias (saldo вместо `saldo` é ok, `sal` não é aceitável)

## 2. Desestruturação

- Prefira **sempre** desestruturar objetos/props quando for usar 2 ou mais propriedades
- Exemplos preferidos:

```ts
// Bom
const { nome, email, cpf } = usuario

// Ruim
const nome = usuario.nome
const email = usuario.email
Em parâmetros de função → preferir desestruturação também (principalmente em React/components):
```

## Linha em branco ao final.

ao final de cada arquivo em que atuar, sempre deixe uma linha em branco ao final do código. nunca desrespeite essa regra
