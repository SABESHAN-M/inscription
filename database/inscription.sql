-- phpMyAdmin SQL Dump
-- version 2.11.6
-- http://www.phpmyadmin.net
--
-- Host: localhost
-- Generation Time: Feb 24, 2026 at 06:25 PM
-- Server version: 5.0.51
-- PHP Version: 5.2.6

SET SQL_MODE="NO_AUTO_VALUE_ON_ZERO";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `inscription`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin`
--

CREATE TABLE `admin` (
  `id` int(11) NOT NULL,
  `username` varchar(20) NOT NULL,
  `password` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `admin`
--

INSERT INTO `admin` (`id`, `username`, `password`) VALUES
(1, 'admin', 'admin');

-- --------------------------------------------------------

--
-- Table structure for table `train_data`
--

CREATE TABLE `train_data` (
  `id` int(11) NOT NULL,
  `img1` varchar(20) NOT NULL,
  `img2` varchar(20) NOT NULL,
  `inscription` varchar(500) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `train_data`
--

INSERT INTO `train_data` (`id`, `img1`, `img2`, `inscription`) VALUES
(1, '33.jpg', '10.jpg', ''),
(2, '33.jpg', '11.jpg', ''),
(3, '33.jpg', '12.jpg', ''),
(4, '33.jpg', '13.jpg', ''),
(5, '33.jpg', '14.jpg', ''),
(6, '33.jpg', '15.jpg', ''),
(7, '33.jpg', '16.jpg', ''),
(8, '33.jpg', '17.jpg', ''),
(9, '33.jpg', '18.jpg', ''),
(10, '33.jpg', '19.jpg', ''),
(11, '33.jpg', '20.jpg', ''),
(12, '33.jpg', '21.jpg', ''),
(13, '33.jpg', '22.jpg', ''),
(14, '33.jpg', '23.jpg', ''),
(15, '33.jpg', '24.jpg', ''),
(16, '33.jpg', '25.jpg', ''),
(17, '33.jpg', '26.jpg', ''),
(18, '33.jpg', '27.jpg', ''),
(19, '33.jpg', '28.jpg', ''),
(20, '33.jpg', '28.jpg', ''),
(21, '36.jpg', '28.jpg', ''),
(22, '36.jpg', '29.jpg', ''),
(23, '36.jpg', '30.jpg', ''),
(24, '36.jpg', '31.jpg', ''),
(25, '36.jpg', '32.jpg', ''),
(26, '36.jpg', '33.jpg', '''After donating a lamp for ''the Great Lord'' and installing the images of the illustrious ''N?kan?r'' and ''the Lord'' we made an endowment for the merit of those among the Tamils of the N?nku-n??u who have been lost and those who have died and also those who have become dumb or speechless because of some calamity.  The endowment will be made apportioning shares of the assets of those persons concerned and with contributions from their relatives.  In respect of those who had ''reached the opposite sho'),
(27, '36.jpg', '34.jpg', ''),
(28, '36.jpg', '35.jpg', ''),
(29, '36.jpg', '36.jpg', 'This endowment dharma made by the Tamils will be maintained and praised in this wide world surrounded by the ocean, during successive ages.  There is at M?kkotai one Dharmapalan, a spotless ascetic, a firm adherent of the original and pristine dharma, whose flawless thoughts are full of compassion for all beings like unto the meritorious one sat under the Bodhi tree.'),
(30, '36.jpg', '37.jpg', 'The irrigated and dry lands of Kirikan?akirik?mam and Ur?kirik?mam, which have as their boundaries the sea on the east, the (slab of) stone on the south, the locality of Ettakamp? on the west and the stone carved with the figure of a trident on the north, including trees that are growing up, all objects (such as) temples, trees that are growing and wells sunk below (the ground) within these boundaries are granted to the temple (God) of Maccak?svaram on K??aparvatam otherwise called Tiruk??amalai'),
(31, '36.jpg', '38.jpg', ''),
(32, '36.jpg', '39.jpg', ''),
(33, '36.jpg', '40.jpg', 'king Rajar?ja R?jakesari vanmar alias Sri Rájar?jatevar, who having conceived in his mind that, like the goddess Tirumakal (Lakshmi), the damsel named the Great Earth had become his own, was pleased to destroy the ships at K?ntalur-c-C?lai, took with the aid of his highly powerful and victorious army, Venkai-n?tu, Kanka p?ti.. Nulampap?ti, Ta?ikaip?ti, Kutamalainatu, Kollam, Kalinkam, the province of Ilam  the conquest of which brought (him) fame in the eight quarters, and Irattap??i Seven and a'),
(34, '36.jpg', '41.jpg', 'Goddess of the earth, the Goddess of Victory in battle and the beautiful and matchless Goddess of Fortune, who had become his great queens, gave him pleasure, while (his own) illustrious queen was prospering -  - conquered with (his) great and warlike army Itaiturai-n??u (Raichur Doab), Van?vasi, the roads (to which are bounded by) continuous walls of trees; Kollippakkai, whose walls were surrounded by cul?i trees; Ma??aikka?akkam (Karnataka) of unapproachable strength the crown of the King of I'),
(35, '36.jpg', '44.jpg', 'In (his) life of high prosperity, (during which he) rejoiced that, while fortune, having become constant, was increasing, the goddess of the great earth, the goddess of victory in battle, and the matchless goddess of fame had become his great queens, conquered with (his) great and war like army Idaiturai nätu;  Vanaväsi, whose warriors (were protected by) walls of continuous forests;  Kollippäkkai, whose walls were surrounded by sulli (trees);  Mannaikkadakam of unapproachable'),
(36, '37.jpg', '51.jpg', 'The crown of Sundara and the pearl - necklace of Indra, which the king of the south (ie., the Pändya) had previously given up to that (king of llam).  The agent of Rajendra (Cola tevar) who is exercising authority as the supreme commander and seized and took away from Ilam otherwise called mummu icola-maalam the crown that was the inheritance of the Pandya (lineage of) kings, the crown of the King of Ilam, the crown of his queen and his consorts.'),
(37, '37.jpg', '52.jpg', '''In the twenty-fourth year of the illustrious King Rajendra Colan, they constructed the elegant building called (temple) Ayirattaññürruvan - ampalam for the Aññurruvar attached to the virar-v??am of selected heroes of Ir?c?ntira - Colan.  In the twenty-fourth year of Parak?cari t?var who conquered Purvat?cam, the country of the Ganges and Ka??ram, Pelav?n araiyan, a leader of the warriors of the N?n?desis, caused to be constructed this strong and beautiful Aññurruvan - ampalam, '),
(38, '37.jpg', '54.jpg', 'From the .... year of the reign of the.....king Rajar?ja R?jakesari vanmar alias Sri Rájar?jatevar, who having conceived in his mind that, like the goddess Tirumakal (Lakshmi), the damsel named the Great Earth had become his own, was pleased to destroy the ships at K?ntalur-c-C?lai, took with the aid of his highly powerful and victorious army, Venkai-n?tu, Kanka p?ti.. Nulampap?ti, Ta?ikaip?ti, Kutamalainatu, Kollam, Kalinkam, the province of Ilam.'),
(39, '37.jpg', '45.jpg', 'Ma??aikka?akkam (Karnataka) of unapproachable strength the crown of the King of Ilam, (which is situated in the midst of) the rough sea; the exceedingly beautiful crown of the queen of the King of that (country); the beautiful crown which the P??dya King had left (in the custody of the King of Ilam) with him; the pearl-necklace of Indra; the whole of Ilama??alam surrounded by the waves of the ocean; the crown praised by many, a family inheritance, which was worn by the King of Kera?a who had an '),
(40, '37.jpg', '46.jpg', 'The crown of Sundara and the pearl - necklace of Indra, which the king of the south (ie., the Pändya) had previously given up to that (king of llam).  The agent of Rajendra (Cola tevar) who is exercising authority as the supreme commander and seized and took away from Ilam otherwise called mummu?icola-ma??alam the crown that was the inheritance of the Pandya (lineage of) kings, the crown of the King of Ilam, the crown of his queen and his consorts)''  M?t?ttam otherwise called Ir?carácapu(ram), J'),
(41, '37.jpg', '60.jpg', ''),
(42, '37.jpg', '61.jpg', ''),
(43, '37.jpg', '62.jpg', ''),
(44, '37.jpg', '63.jpg', ''),
(45, '37.jpg', '64.jpg', ''),
(46, '37.jpg', '65.jpg', ''),
(47, '37.jpg', '66.jpg', ''),
(48, '37.jpg', '67.jpg', ''),
(49, '37.jpg', '68.jpg', ''),
(50, '37.jpg', '75.jpg', ''),
(51, '40.jpg', '137.jpg', ''),
(52, '40.jpg', '138.jpg', ''),
(53, '40.jpg', '139.jpg', ''),
(54, '40.jpg', '140.jpg', ''),
(55, '40.jpg', '141.jpg', ''),
(56, '40.jpg', '142.jpg', ''),
(57, '40.jpg', '143.jpg', ''),
(58, '40.jpg', '144.jpg', ''),
(59, '40.jpg', '145.jpg', ''),
(60, '40.jpg', '146.jpg', ''),
(61, '40.jpg', '147.jpg', ''),
(62, '40.jpg', '148.jpg', ''),
(63, '40.jpg', '149.jpg', ''),
(64, '40.jpg', '150.jpg', ''),
(65, '40.jpg', '151.jpg', ''),
(66, '41.jpg', '33.jpg', ''),
(67, '41.jpg', '34.jpg', ''),
(68, '41.jpg', '35.jpg', ''),
(69, '41.jpg', '36.jpg', ''),
(70, '41.jpg', '37.jpg', ''),
(71, '41.jpg', '38.jpg', ''),
(72, '41.jpg', '39.jpg', ''),
(73, '41.jpg', '40.jpg', ''),
(74, '41.jpg', '41.jpg', ''),
(75, '41.jpg', '42.jpg', ''),
(76, '41.jpg', '43.jpg', ''),
(77, '41.jpg', '44.jpg', ''),
(78, '41.jpg', '45.jpg', ''),
(79, '41.jpg', '46.jpg', ''),
(80, '41.jpg', '47.jpg', ''),
(81, '44.jpg', '4.jpg', ''),
(82, '44.jpg', '5.jpg', ''),
(83, '44.jpg', '6.jpg', ''),
(84, '44.jpg', '7.jpg', ''),
(85, '44.jpg', '8.jpg', ''),
(86, '44.jpg', '9.jpg', ''),
(87, '44.jpg', '10.jpg', ''),
(88, '44.jpg', '11.jpg', ''),
(89, '44.jpg', '12.jpg', ''),
(90, '44.jpg', '13.jpg', ''),
(91, '44.jpg', '14.jpg', ''),
(92, '44.jpg', '15.jpg', ''),
(93, '44.jpg', '16.jpg', ''),
(94, '44.jpg', '17.jpg', ''),
(95, '44.jpg', '18.jpg', ''),
(96, '45.jpg', '103.jpg', ''),
(97, '45.jpg', '104.jpg', ''),
(98, '45.jpg', '105.jpg', ''),
(99, '45.jpg', '106.jpg', ''),
(100, '45.jpg', '107.jpg', ''),
(101, '45.jpg', '108.jpg', ''),
(102, '45.jpg', '109.jpg', ''),
(103, '45.jpg', '110.jpg', ''),
(104, '45.jpg', '111.jpg', ''),
(105, '45.jpg', '112.jpg', ''),
(106, '45.jpg', '113.jpg', ''),
(107, '45.jpg', '114.jpg', ''),
(108, '45.jpg', '115.jpg', ''),
(109, '45.jpg', '116.jpg', ''),
(110, '45.jpg', '117.jpg', ''),
(111, '46.jpg', '146.jpg', ''),
(112, '46.jpg', '147.jpg', ''),
(113, '46.jpg', '148.jpg', ''),
(114, '46.jpg', '149.jpg', ''),
(115, '46.jpg', '150.jpg', ''),
(116, '46.jpg', '151.jpg', ''),
(117, '46.jpg', '152.jpg', ''),
(118, '46.jpg', '153.jpg', ''),
(119, '46.jpg', '154.jpg', ''),
(120, '46.jpg', '155.jpg', ''),
(121, '46.jpg', '156.jpg', ''),
(122, '46.jpg', '157.jpg', ''),
(123, '46.jpg', '158.jpg', ''),
(124, '46.jpg', '159.jpg', ''),
(125, '46.jpg', '160.jpg', ''),
(126, '51.jpg', '161.jpg', ''),
(127, '51.jpg', '162.jpg', ''),
(128, '51.jpg', '163.jpg', ''),
(129, '51.jpg', '164.jpg', ''),
(130, '51.jpg', '165.jpg', ''),
(131, '51.jpg', '166.jpg', ''),
(132, '51.jpg', '167.jpg', ''),
(133, '51.jpg', '168.jpg', ''),
(134, '51.jpg', '170.jpg', ''),
(135, '51.jpg', '171.jpg', ''),
(136, '51.jpg', '172.jpg', ''),
(137, '51.jpg', '173.jpg', ''),
(138, '51.jpg', '174.jpg', ''),
(139, '51.jpg', '175.jpg', ''),
(140, '51.jpg', '176.jpg', ''),
(141, '54.jpg', '116.jpg', ''),
(142, '54.jpg', '117.jpg', ''),
(143, '54.jpg', '118.jpg', ''),
(144, '54.jpg', '119.jpg', ''),
(145, '54.jpg', '120.jpg', ''),
(146, '54.jpg', '121.jpg', ''),
(147, '54.jpg', '122.jpg', ''),
(148, '54.jpg', '123.jpg', ''),
(149, '54.jpg', '124.jpg', ''),
(150, '54.jpg', '125.jpg', ''),
(151, '54.jpg', '126.jpg', ''),
(152, '54.jpg', '127.jpg', ''),
(153, '54.jpg', '128.jpg', ''),
(154, '54.jpg', '129.jpg', ''),
(155, '54.jpg', '130.jpg', ''),
(156, '56.jpg', '98.jpg', ''),
(157, '56.jpg', '99.jpg', ''),
(158, '56.jpg', '100.jpg', ''),
(159, '56.jpg', '101.jpg', ''),
(160, '56.jpg', '102.jpg', ''),
(161, '56.jpg', '103.jpg', ''),
(162, '56.jpg', '104.jpg', ''),
(163, '56.jpg', '105.jpg', ''),
(164, '56.jpg', '106.jpg', ''),
(165, '56.jpg', '107.jpg', ''),
(166, '56.jpg', '108.jpg', ''),
(167, '56.jpg', '109.jpg', ''),
(168, '56.jpg', '110.jpg', ''),
(169, '56.jpg', '111.jpg', ''),
(170, '56.jpg', '112.jpg', '');

-- --------------------------------------------------------

--
-- Table structure for table `user`
--

CREATE TABLE `user` (
  `id` int(11) NOT NULL,
  `name` varchar(20) NOT NULL,
  `mobile` bigint(20) NOT NULL,
  `email` varchar(20) NOT NULL,
  `username` varchar(20) NOT NULL,
  `password` varchar(20) NOT NULL,
  `date_join` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `user`
--

