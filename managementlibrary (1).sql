-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 12, 2025 at 10:10 AM
-- Server version: 10.4.27-MariaDB
-- PHP Version: 8.2.0

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `managementlibrary`
--

-- --------------------------------------------------------

--
-- Table structure for table `books`
--

CREATE TABLE `books` (
  `Bid` int(11) NOT NULL,
  `BName` varchar(50) NOT NULL,
  `BAuthor` varchar(50) NOT NULL,
  `BPublisher` varchar(50) NOT NULL,
  `BPrice` varchar(50) NOT NULL,
  `BQuantity` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `books`
--

INSERT INTO `books` (`Bid`, `BName`, `BAuthor`, `BPublisher`, `BPrice`, `BQuantity`) VALUES
(1, 'asha', 'asha ashe', 'ashwwhbjh', '50', '2'),
(3, 'kjhgfd', 'hgtfre', 'uytre', '66', '6');

-- --------------------------------------------------------

--
-- Table structure for table `issuebooks`
--

CREATE TABLE `issuebooks` (
  `Idnum` int(11) NOT NULL,
  `Stid` varchar(50) NOT NULL,
  `StName` varchar(50) NOT NULL,
  `Bookid` varchar(50) NOT NULL,
  `BookName` varchar(50) NOT NULL,
  `issueDate` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `issuebooks`
--

INSERT INTO `issuebooks` (`Idnum`, `Stid`, `StName`, `Bookid`, `BookName`, `issueDate`) VALUES
(1, '1', 'jefrin', '1', 'ash', '2/12/25'),
(2, '3', 'jebin', '3', 'kjhgfd', '12/12/25');

-- --------------------------------------------------------

--
-- Table structure for table `librarian_data`
--

CREATE TABLE `librarian_data` (
  `LId` int(11) NOT NULL,
  `LName` varchar(50) NOT NULL,
  `Lphone` varchar(50) NOT NULL,
  `Lpaswd` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `librarian_data`
--

INSERT INTO `librarian_data` (`LId`, `LName`, `Lphone`, `Lpaswd`) VALUES
(1, 'xx', '4567', 'xx'),
(2, 'jenish', '7654', '123'),
(3, 'abi', '34567', 'abi'),
(4, 'abisha', '987654536', '123'),
(5, 'jefrin', '2345678', '123'),
(6, 'jefri', '234567', '123'),
(7, 'abi', '34567', '123'),
(8, 'anu', '3456', '124'),
(9, 'abi', '1234567', 'abi'),
(10, 'aji', '234567', 'aji'),
(11, 'asd', '567', 'ds'),
(12, 'jenisha', '7654', '123');

-- --------------------------------------------------------

--
-- Table structure for table `returnbooks`
--

CREATE TABLE `returnbooks` (
  `rnum` int(11) NOT NULL,
  `stid` varchar(50) NOT NULL,
  `bookid` varchar(50) NOT NULL,
  `BookName` varchar(50) NOT NULL,
  `issudate` varchar(50) NOT NULL,
  `returndate` varchar(50) NOT NULL,
  `fine` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `returnbooks`
--

INSERT INTO `returnbooks` (`rnum`, `stid`, `bookid`, `BookName`, `issudate`, `returndate`, `fine`) VALUES
(1, '3', '3', 'kjhgfd', '12/12/25', '23/12/25', 'Rs 300'),
(2, '1', '1', 'ash', '2/12/25', '27/12/25', 'Rs 1000');

-- --------------------------------------------------------

--
-- Table structure for table `studentdetail`
--

CREATE TABLE `studentdetail` (
  `SId` int(11) NOT NULL,
  `SName` varchar(50) NOT NULL,
  `SDepartment` varchar(50) NOT NULL,
  `Ssem` varchar(50) NOT NULL,
  `Sphone` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `studentdetail`
--

INSERT INTO `studentdetail` (`SId`, `SName`, `SDepartment`, `Ssem`, `Sphone`) VALUES
(1, 'jefrin', 'BA', 'Third Semester', '765432'),
(3, 'jebih', 'BA', 'Second Semester', '76543');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `books`
--
ALTER TABLE `books`
  ADD PRIMARY KEY (`Bid`);

--
-- Indexes for table `issuebooks`
--
ALTER TABLE `issuebooks`
  ADD PRIMARY KEY (`Idnum`);

--
-- Indexes for table `librarian_data`
--
ALTER TABLE `librarian_data`
  ADD PRIMARY KEY (`LId`);

--
-- Indexes for table `returnbooks`
--
ALTER TABLE `returnbooks`
  ADD PRIMARY KEY (`rnum`);

--
-- Indexes for table `studentdetail`
--
ALTER TABLE `studentdetail`
  ADD PRIMARY KEY (`SId`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `books`
--
ALTER TABLE `books`
  MODIFY `Bid` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `issuebooks`
--
ALTER TABLE `issuebooks`
  MODIFY `Idnum` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `librarian_data`
--
ALTER TABLE `librarian_data`
  MODIFY `LId` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- AUTO_INCREMENT for table `returnbooks`
--
ALTER TABLE `returnbooks`
  MODIFY `rnum` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `studentdetail`
--
ALTER TABLE `studentdetail`
  MODIFY `SId` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
