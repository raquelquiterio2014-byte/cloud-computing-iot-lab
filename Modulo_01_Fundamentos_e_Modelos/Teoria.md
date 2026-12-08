# Módulo 1 — Fundamentos, Modelos de Serviço e Implantação em Nuvem

Notas de estudo — Computação em Nuvem, HBR / Empreendendo IoT, Profa. Emely Silva, aulas 2 e 3.

## 1.1 Decisão arquitetural e econômica
CapEx: investimento em infraestrutura. OpEx: despesas operacionais. Superprovisionamento gera ociosidade; subprovisionamento pode causar indisponibilidade. A nuvem permite ajustar capacidade à demanda, mas exige gestão de custos.

### Cinco características NIST
Autoatendimento sob demanda; amplo acesso à rede; agrupamento de recursos; elasticidade rápida; serviço mensurado.

## 1.2 Evolução
Bare-metal → virtualização por hypervisor → nuvem com virtualização, SDN e automação por APIs.

## 1.3 Implantação
| Modelo | Característica |
|---|---|
| Local | Infraestrutura própria |
| Pública | Recursos de provedor externo |
| Privada | Uso exclusivo de uma organização |
| Híbrida | Integração de ambientes privados/locais e públicos |
| Multicloud | Uso de múltiplos provedores |

## 1.4 Serviços e responsabilidade compartilhada
| Modelo | Provedor | Cliente |
|---|---|---|
| IaaS | Hardware e virtualização | SO, patches, código, dados e acessos |
| PaaS | Infraestrutura, SO e runtime | Código, dados e acessos |
| FaaS | Infraestrutura e ambiente de execução | Funções, dados e acessos |
| SaaS | Infraestrutura e aplicação | Usuários, permissões e governança dos dados |

FaaS: execução orientada a eventos, adequada a cargas intermitentes. Custos de armazenamento, rede e monitoramento podem permanecer.

Referências indicadas na apostila: NIST SP 800-145 (Mell & Grance, 2011), Erl et al., Marinescu.
