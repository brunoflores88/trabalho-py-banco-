-- phpMyAdmin SQL Dump
-- Banco de dados para a versão alternativa do projeto

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "-03:00";

CREATE DATABASE IF NOT EXISTS `autocenter_db`;
USE `autocenter_db`;

-- --------------------------------------------------------

CREATE TABLE `tb_cliente` (
  `id_cliente` int(11) NOT NULL AUTO_INCREMENT,
  `nome_completo` varchar(80) DEFAULT NULL,
  `documento_cpf` varchar(20) DEFAULT NULL,
  `contato_tel` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`id_cliente`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `tb_veiculo` (
  `id_veiculo` int(11) NOT NULL AUTO_INCREMENT,
  `fabrica_marca` varchar(50) DEFAULT NULL,
  `nome_modelo` varchar(50) DEFAULT NULL,
  `registro_placa` varchar(20) DEFAULT NULL,
  `ref_cliente_id` int(11) DEFAULT NULL,
  PRIMARY KEY (`id_veiculo`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `tb_servico` (
  `id_servico` int(11) NOT NULL AUTO_INCREMENT,
  `titulo_servico` varchar(100) DEFAULT NULL,
  `detalhes` text DEFAULT NULL,
  `preco` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`id_servico`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `tb_os` (
  `id_os` int(11) NOT NULL AUTO_INCREMENT,
  `data_registro` varchar(20) DEFAULT NULL,
  `situacao` varchar(50) DEFAULT NULL,
  `custo_total` varchar(20) DEFAULT NULL,
  `ref_cliente_id` int(11) DEFAULT NULL,
  `ref_veiculo_id` int(11) DEFAULT NULL,
  PRIMARY KEY (`id_os`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

COMMIT;
