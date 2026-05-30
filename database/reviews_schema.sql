--
-- Table structure for table `reviews`
--

CREATE TABLE IF NOT EXISTS `reviews` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `product_id` int(11) NOT NULL,
  `user_id` int(11) DEFAULT NULL,
  `reviewer_name` varchar(100) NOT NULL,
  `rating` int(11) NOT NULL,
  `comment` text NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping dummy reviews for table `reviews`
--

INSERT INTO `reviews` (`product_id`, `user_id`, `reviewer_name`, `rating`, `comment`) VALUES
(1, 9, 'Nur Mohsin', 5, 'Excellent fitting and very comfortable cotton fabric. Highly recommended!'),
(1, 12, 'Mukul', 4, 'Good quality shirt, the print is nice. Fits slightly smaller than expected, but overall good.'),
(2, 9, 'Nur Mohsin', 5, 'Very premium leather wallet. It has plenty of card slots and double zippers are very smooth.'),
(3, 13, 'Robin', 4, 'Very comfortable loafers. The sole feels soft and it looks extremely stylish with formals.');
