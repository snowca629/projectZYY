-- MySQL dump 10.13  Distrib 5.7.37, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: herbdb
-- ------------------------------------------------------
-- Server version	5.7.37

create database herbdb;
/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `herbs`
--

DROP TABLE IF EXISTS `herbs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `herbs` (
  `herb_num` int(11) NOT NULL AUTO_INCREMENT,
  `herb_label` varchar(50) NOT NULL,
  `herb_name` varchar(50) NOT NULL,
  `herb_desc` text,
  `herb_effect` text,
  `herb_usage` text,
  PRIMARY KEY (`herb_num`)
) ENGINE=InnoDB AUTO_INCREMENT=44 DEFAULT CHARSET=utf8mb4;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `herbs`
--

LOCK TABLES `herbs` WRITE;
/*!40000 ALTER TABLE `herbs` DISABLE KEYS */;
INSERT INTO `herbs` VALUES (1,'renshen','人参','五加科植物，补气圣药，被誉为百草之王。','大补元气，益气生津，安神益智。','泡水、煲汤、炖服'),(2,'danggui','当归','伞形科植物，主要产于甘肃岷县。','补血活血，调经止痛，润肠通便。','煲汤、炖肉、药膳'),(3,'huangqi','黄芪','豆科植物，根入药。','益气固表，托毒生肌，利尿消肿。','煲汤、泡水、炖鸡'),(4,'gouqi','枸杞子','茄科植物枸杞的成熟果实。','滋补肝肾，益精明目。','泡水、煲汤、泡酒'),(5,'dihuang','熟地黄','玄参科植物地黄的块根，经蒸制而成。','补血滋阴，益精填髓。','煎汤、药膳'),(6,'shanyao','山药','薯蓣科植物，多年生草本。','补脾养胃，生津益肺，补肾涩精。','煮粥、煲汤、蒸食'),(7,'baizhu','白术','菊科多年生草本植物。','健脾益气，燥湿利水，止汗安胎。','煎汤、煲汤'),(8,'fuling','茯苓','多孔菌科真菌的干燥菌核。','健脾利水，宁心安神。','煲汤、打粉冲服'),(9,'chuanxiong','川芎','伞形科植物，主要产于四川。','活血行气，祛风止痛。','煎汤、炖鸡'),(10,'danshen','丹参','唇形科植物，根入药。','活血化瘀，凉血消痈，养心安神。','煎汤、药酒'),(11,'banxia','半夏','天南星科植物，块茎入药。','燥湿化痰，降逆止呕，消痞散结。','炮制后煎汤'),(12,'gancao','甘草','豆科植物根茎。','补脾益气，润肺止咳，调和药性。','煎汤、泡水'),(13,'mahuang','麻黄','麻黄科植物地上茎。','发汗解表，宣肺平喘，利水消肿。','煎汤'),(14,'chaihu','柴胡','伞形科植物根。','疏肝解郁，和解表里，升举阳气。','煎汤'),(15,'baishao','白芍','毛茛科植物根。','养血柔肝，缓急止痛，敛阴止汗。','煎汤、炖汤'),(16,'shengjiang','生姜','姜科植物新鲜根茎。','发汗解表，温中止呕，化痰止咳。','煎汤、煮粥、调味'),(17,'dazao','大枣','鼠李科植物果实。','补中益气，养血安神。','煮粥、煲汤、泡茶'),(18,'chenpi','陈皮','芸香科植物橘皮。','理气健脾，燥湿化痰。','煎汤、调味'),(19,'huoxiang','藿香','唇形科植物，芳香药材。','化湿解暑，和中止呕。','煎汤、泡水'),(20,'yiyiren','薏苡仁','禾本科植物薏苡的种仁。','健脾渗湿，利水消肿，除痹排脓。','煮粥、煲汤'),(21,'aiye','艾叶','菊科植物艾的叶，性温，味苦辛。','散寒止痛，温经止血，安胎。','常用于艾灸、煎汤或泡脚。'),(22,'baibiandou','白扁豆','豆科植物白扁豆的成熟种子，性微温，味甘。','健脾化湿，和中消暑。','可煮粥、煲汤。'),(23,'baibu','百部','百部科植物百部的块根，性微温，味甘苦。','润肺止咳，杀虫灭虱。','可煎汤或泡水。'),(24,'baidoukou','白豆蔻','姜科植物白豆蔻的干燥果实，性温，味辛。','化湿行气，温中止呕。','可入药膳或煎汤。'),(25,'baihe','百合','百合科植物百合的鳞茎，性微寒，味甘。','养阴润肺，清心安神。','常用于煮粥、煲汤、甜品。'),(26,'cangzhu','苍术','菊科植物苍术的根茎，性温，味辛苦。','燥湿健脾，祛风湿，明目。','可煎汤或入丸散。'),(27,'cansha','蚕砂','家蚕的干燥粪便，性温，味甘辛。','祛风除湿，和胃化浊。','多用于煎汤。'),(28,'dangshen','党参','桔梗科植物党参的根，性平，味甘。','补中益气，健脾益肺。','可炖汤或煎服。'),(29,'ezhu','莪术','姜科植物莪术的块根，性温，味苦辛。','破血行气，消积止痛。','多煎汤服。'),(30,'foshou','佛手','芸香科植物佛手的果实，性温，味辛苦酸。','疏肝理气，和胃止痛。','可泡茶、煎汤。'),(32,'honghua','红花','菊科植物红花的花，性温，味辛。','活血通经，散瘀止痛。','煎汤内服，或入丸散。'),(33,'hongteng','红藤','豆科植物鸡血藤的藤茎，性平，味苦。','清热解毒，活血止痛。','多煎汤服。'),(34,'huaihua','槐花','豆科植物槐的花蕾，性微寒，味苦。','清热凉血，止血。','可煎汤或制成槐花蜜。'),(35,'jiangcan','僵蚕','家蚕感染僵菌后干燥的虫体，性平，味咸辛。','息风止痉，祛风止痛，化痰散结。','多煎汤服。'),(36,'jingjie','荆芥','唇形科植物荆芥的地上部分，性微温，味辛。','解表散风，透疹，止血。','煎汤内服或煎水洗用。'),(37,'jinyinhua','金银花','忍冬科植物忍冬的花蕾，性寒，味甘。','清热解毒，疏散风热。','常用于泡茶或煎汤。'),(38,'mudanpi','牡丹皮','牡丹的根皮，性寒，味苦辛。','清热凉血，活血散瘀。','煎汤或入丸散。'),(39,'niubangzi','牛蒡子','菊科植物牛蒡的果实，性寒，味辛苦。','疏散风热，解毒透疹，利咽。','可煎汤或入丸散。'),(40,'zhuling','猪苓','多孔菌科真菌猪苓的菌核，性平，味甘淡。','利水渗湿。','煎汤内服。'),(41,'zhuru','竹茹','禾本科植物青皮竹的干燥中层，性微寒，味甘。','清热化痰，除烦止呕。','煎汤或入药膳。'),(42,'zhuye','竹叶','禾本科植物竹的叶子，性寒，味甘淡。','清热除烦，生津利尿。','多煎汤或泡茶。'),(43,'zicao','紫草','紫草科植物紫草的根，性寒，味甘咸。','凉血活血，解毒透疹。','煎汤或外敷。');
/*!40000 ALTER TABLE `herbs` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-02-01 15:57:11
