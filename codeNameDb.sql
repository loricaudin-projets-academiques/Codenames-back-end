/*M!999999\- enable the sandbox mode */ 
-- MariaDB dump 10.19-11.5.2-MariaDB, for osx10.20 (arm64)
--
-- Host: localhost    Database: CodeName
-- ------------------------------------------------------
-- Server version	11.5.2-MariaDB

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*M!100616 SET @OLD_NOTE_VERBOSITY=@@NOTE_VERBOSITY, NOTE_VERBOSITY=0 */;

--
-- Table structure for table `Results`
--

DROP TABLE IF EXISTS `Results`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Results` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `idUser` int(11) DEFAULT NULL,
  `hasWon` tinyint(1) DEFAULT NULL,
  `numberOfStrokes` int(11) DEFAULT NULL,
  `numberOfErrors` int(11) DEFAULT NULL,
  `idRound` int(11) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `idUser` (`idUser`),
  KEY `idRound` (`idRound`),
  CONSTRAINT `results_ibfk_1` FOREIGN KEY (`idUser`) REFERENCES `Users` (`id`),
  CONSTRAINT `results_ibfk_2` FOREIGN KEY (`idRound`) REFERENCES `Rounds` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Results`
--

LOCK TABLES `Results` WRITE;
/*!40000 ALTER TABLE `Results` DISABLE KEYS */;
/*!40000 ALTER TABLE `Results` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Rounds`
--

DROP TABLE IF EXISTS `Rounds`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Rounds` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `idUser` int(11) DEFAULT NULL,
  `matrix` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`matrix`)),
  PRIMARY KEY (`id`),
  KEY `idUser` (`idUser`),
  CONSTRAINT `rounds_ibfk_1` FOREIGN KEY (`idUser`) REFERENCES `Users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Rounds`
--

LOCK TABLES `Rounds` WRITE;
/*!40000 ALTER TABLE `Rounds` DISABLE KEYS */;
/*!40000 ALTER TABLE `Rounds` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Users`
--

DROP TABLE IF EXISTS `Users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(255) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Users`
--

LOCK TABLES `Users` WRITE;
/*!40000 ALTER TABLE `Users` DISABLE KEYS */;
/*!40000 ALTER TABLE `Users` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Words`
--

DROP TABLE IF EXISTS `Words`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Words` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `value` varchar(255) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=402 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Words`
--

LOCK TABLES `Words` WRITE;
/*!40000 ALTER TABLE `Words` DISABLE KEYS */;
INSERT INTO `Words` VALUES
(2,'Afrique'),
(3,'Aiguille'),
(4,'Aile'),
(5,'Air'),
(6,'Alien'),
(7,'Allemagne'),
(8,'Alpes'),
(9,'Amour'),
(10,'Ampoule'),
(11,'Amérique'),
(12,'Ange'),
(13,'Angleterre'),
(14,'Anneau'),
(15,'Appareil'),
(16,'Araignée'),
(17,'Arc'),
(18,'Argent'),
(19,'Asile'),
(20,'Astérix'),
(21,'Atlantique'),
(22,'Atout'),
(23,'Australie'),
(24,'Avion'),
(25,'Avocat'),
(26,'Baguette'),
(27,'Baie'),
(28,'Balance'),
(29,'Baleine'),
(30,'Balle'),
(31,'Ballon'),
(32,'Banane'),
(33,'Banc'),
(34,'Bande'),
(35,'Banque'),
(36,'Bar'),
(37,'Barbe'),
(38,'Base'),
(39,'Bateau'),
(40,'Berlin'),
(41,'Bière'),
(42,'Blé'),
(43,'Bombe'),
(44,'Bon'),
(45,'Botte'),
(46,'Bouche'),
(47,'Bouchon'),
(48,'Bougie'),
(49,'Boulet'),
(50,'Bourse'),
(51,'Bouteille'),
(52,'Bouton'),
(53,'Boîte'),
(54,'Branche'),
(55,'Bretelle'),
(56,'Brique'),
(57,'Bureau'),
(58,'But'),
(59,'Bâton'),
(60,'Bête'),
(61,'Bûche'),
(62,'Bɶuf'),
(63,'Cabinet'),
(64,'Cadre'),
(65,'Cafard'),
(66,'Café'),
(67,'Camembert'),
(68,'Campagne'),
(69,'Canada'),
(70,'Canard'),
(71,'Canne'),
(72,'Canon'),
(73,'Carreau'),
(74,'Carrière'),
(75,'Carte'),
(76,'Carton'),
(77,'Cartouche'),
(78,'Casino'),
(79,'Ceinture'),
(80,'Cellule'),
(81,'Centre'),
(82,'Cercle'),
(83,'Champ'),
(84,'Champagne'),
(85,'Chance'),
(86,'Chapeau'),
(87,'Charge'),
(88,'Charme'),
(89,'Chasse'),
(90,'Chat'),
(91,'Chausson'),
(92,'Chaîne'),
(93,'Chef'),
(94,'Chemise'),
(95,'Cheval'),
(96,'Chevalier'),
(97,'Chien'),
(98,'Chine'),
(99,'Chocolat'),
(100,'Chou'),
(101,'Château'),
(102,'Cinéma'),
(103,'Cirque'),
(104,'Citrouille'),
(105,'Classe'),
(106,'Club'),
(107,'Clé'),
(108,'Cochon'),
(109,'Code'),
(110,'Col'),
(111,'Colle'),
(112,'Commerce'),
(113,'Coq'),
(114,'Corde'),
(115,'Corne'),
(116,'Coton'),
(117,'Coupe'),
(118,'Courant'),
(119,'Couronne'),
(120,'Course'),
(121,'Court'),
(122,'Couteau'),
(123,'Couverture'),
(124,'Critique'),
(125,'Crochet'),
(126,'Cuisine'),
(127,'Cycle'),
(128,'Cɶur'),
(129,'Danse'),
(130,'Dinosaure'),
(131,'Docteur'),
(132,'Don'),
(133,'Dragon'),
(134,'Droit'),
(135,'Droite'),
(136,'Eau'),
(137,'Enceinte'),
(138,'Ensemble'),
(139,'Entrée'),
(140,'Espace'),
(141,'Espagne'),
(142,'Espion'),
(143,'Esprit'),
(144,'Essence'),
(145,'Europe'),
(146,'Facteur'),
(147,'Fantôme'),
(148,'Farce'),
(149,'Fer'),
(150,'Ferme'),
(151,'Feu'),
(152,'Feuille'),
(153,'Figure'),
(154,'Filet'),
(155,'Fin'),
(156,'Flûte'),
(157,'Formule'),
(158,'Fort'),
(159,'Forêt'),
(160,'Fou'),
(161,'Foyer'),
(162,'Fraise'),
(163,'Français'),
(164,'Front'),
(165,'Fuite'),
(166,'Garde'),
(167,'Gauche'),
(168,'Gel'),
(169,'Glace'),
(170,'Gorge'),
(171,'Grain'),
(172,'Grenade'),
(173,'Grue'),
(174,'Grèce'),
(175,'Guerre'),
(176,'Guide'),
(177,'Géant'),
(178,'Génie'),
(179,'Herbe'),
(180,'Himalaya'),
(181,'Histoire'),
(182,'Hiver'),
(183,'Hollywood'),
(184,'Héros'),
(185,'Hôpital'),
(186,'Hôtel'),
(187,'Indien'),
(188,'Iris'),
(189,'Jet'),
(190,'Jeu'),
(191,'Jour'),
(192,'Journal'),
(193,'Jumelles'),
(194,'Jungle'),
(195,'Kangourou'),
(196,'Kiwi'),
(197,'Lait'),
(198,'Langue'),
(199,'Laser'),
(200,'Lentille'),
(201,'Lettre'),
(202,'Licorne'),
(203,'Lien'),
(204,'Ligne'),
(205,'Lion'),
(206,'Liquide'),
(207,'Lit'),
(208,'Livre'),
(209,'Londres'),
(210,'Louche'),
(211,'Lumière'),
(212,'Lune'),
(213,'Lunettes'),
(214,'Luxe'),
(215,'Machine'),
(216,'Magie'),
(217,'Main'),
(218,'Majeur'),
(219,'Maladie'),
(220,'Manche'),
(221,'Manège'),
(222,'Marche'),
(223,'Marin'),
(224,'Marque'),
(225,'Marron'),
(226,'Mars'),
(227,'Maîtresse'),
(228,'Membre'),
(229,'Menu'),
(230,'Meuble'),
(231,'Microscope'),
(232,'Miel'),
(233,'Millionaire'),
(234,'Mine'),
(235,'Mineur'),
(236,'Mode'),
(237,'Molière'),
(238,'Mort'),
(239,'Mouche'),
(240,'Moule'),
(241,'Mousse'),
(242,'Moustache'),
(243,'Mémoire'),
(244,'Nain'),
(245,'Napoléon'),
(246,'Neige'),
(247,'New-York'),
(248,'Ninja'),
(249,'Noir'),
(250,'Note'),
(251,'Noël'),
(252,'Nuit'),
(253,'Numéro'),
(254,'Nɶud'),
(255,'Oiseau'),
(256,'Opéra'),
(257,'Opération'),
(258,'Or'),
(259,'Orange'),
(260,'Ordre'),
(261,'Page'),
(262,'Paille'),
(263,'Palais'),
(264,'Palme'),
(265,'Papier'),
(266,'Parachute'),
(267,'Paris'),
(268,'Partie'),
(269,'Passe'),
(270,'Patron'),
(271,'Pendule'),
(272,'Pensée'),
(273,'Perle'),
(274,'Peste'),
(275,'Phare'),
(276,'Physique'),
(277,'Piano'),
(278,'Pied'),
(279,'Pigeon'),
(280,'Pile'),
(281,'Pilote'),
(282,'Pingouin'),
(283,'Pirate'),
(284,'Pièce'),
(285,'Place'),
(286,'Plage'),
(287,'Plan'),
(288,'Planche'),
(289,'Plante'),
(290,'Plat'),
(291,'Plateau'),
(292,'Plume'),
(293,'Point'),
(294,'Poire'),
(295,'Poison'),
(296,'Poisson'),
(297,'Police'),
(298,'Pomme'),
(299,'Pompe'),
(300,'Portable'),
(301,'Poste'),
(302,'Pouce'),
(303,'Poêle'),
(304,'Princesse'),
(305,'Prise'),
(306,'Prêt'),
(307,'Pyramide'),
(308,'Pétrole'),
(309,'Pêche'),
(310,'Pôle'),
(311,'Quartier'),
(312,'Queue'),
(313,'Radio'),
(314,'Raie'),
(315,'Rame'),
(316,'Rat'),
(317,'Rayon'),
(318,'Recette'),
(319,'Reine'),
(320,'Religieuse'),
(321,'Remise'),
(322,'Requin'),
(323,'Restaurant'),
(324,'Robe'),
(325,'Robot'),
(326,'Roi'),
(327,'Rome'),
(328,'Ronde'),
(329,'Rose'),
(330,'Rouge'),
(331,'Rouleau'),
(332,'Roulette'),
(333,'Russie'),
(334,'Règle'),
(335,'Résistance'),
(336,'Révolution'),
(337,'Sardine'),
(338,'Satellite'),
(339,'Schtroumpf'),
(340,'Science'),
(341,'Scène'),
(342,'Sens'),
(343,'Sept'),
(344,'Serpent'),
(345,'Sirène'),
(346,'Siège'),
(347,'Sol'),
(348,'Soldat'),
(349,'Soleil'),
(350,'Solution'),
(351,'Somme'),
(352,'Sorcière'),
(353,'Sortie'),
(354,'Souris'),
(355,'Table'),
(356,'Tableau'),
(357,'Talon'),
(358,'Tambour'),
(359,'Temple'),
(360,'Temps'),
(361,'Tennis'),
(362,'Terre'),
(363,'Timbre'),
(364,'Titre'),
(365,'Toile'),
(366,'Tokyo'),
(367,'Tour'),
(368,'Trait'),
(369,'Trou'),
(370,'Trésor'),
(371,'Tube'),
(372,'Tuile'),
(373,'Tête'),
(374,'Uniforme'),
(375,'Vague'),
(376,'Vaisseau'),
(377,'Vampire'),
(378,'Vase'),
(379,'Vent'),
(380,'Verre'),
(381,'Vert'),
(382,'Vie'),
(383,'Vin'),
(384,'Visage'),
(385,'Vision'),
(386,'Voile'),
(387,'Voiture'),
(388,'Vol'),
(389,'Voleur'),
(390,'Volume'),
(391,'Zéro'),
(392,'Échelle'),
(393,'Éclair'),
(394,'École'),
(395,'Égalité'),
(396,'Égypte'),
(397,'Éponge'),
(398,'Étoile'),
(399,'Étude'),
(400,'Œil'),
(401,'Œuf');
/*!40000 ALTER TABLE `Words` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*M!100616 SET NOTE_VERBOSITY=@OLD_NOTE_VERBOSITY */;

-- Dump completed on 2024-10-06 17:23:58
