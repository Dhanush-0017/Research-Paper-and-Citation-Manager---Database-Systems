-- Seed data for Research Paper and Citation Manager
-- Run after schema.sql: psql -d research_manager -f seed_all.sql

-- Venues
INSERT INTO venue (venue_id, name, type, publisher, country) VALUES
(1, 'Neural Information Processing Systems (NeurIPS)', 'conference', 'NeurIPS Foundation', 'USA'),
(2, 'International Conference on Machine Learning (ICML)', 'conference', 'PMLR', 'USA'),
(3, 'Conference on Computer Vision and Pattern Recognition (CVPR)', 'conference', 'IEEE', 'USA'),
(4, 'Association for Computational Linguistics (ACL)', 'conference', 'ACL', 'USA'),
(5, 'arXiv', 'preprint', 'Cornell University', 'USA'),
(6, 'Nature', 'journal', 'Springer Nature', 'UK'),
(7, 'Operating Systems Design and Implementation (OSDI)', 'conference', 'USENIX', 'USA'),
(8, 'ACM Symposium on Operating Systems Principles (SOSP)', 'conference', 'ACM', 'USA'),
(9, 'International Conference on Learning Representations (ICLR)', 'conference', 'ICLR', 'USA'),
(10, 'Journal of Machine Learning Research (JMLR)', 'journal', 'MIT Press', 'USA')
ON CONFLICT DO NOTHING;

-- Authors
INSERT INTO author (author_id, first_name, last_name, email, affiliation) VALUES
(1, 'Ashish', 'Vaswani', 'avaswani@google.com', 'Google Brain'),
(2, 'Noam', 'Shazeer', NULL, 'Google Brain'),
(3, 'Illia', 'Polosukhin', NULL, 'Google Brain'),
(4, 'Jacob', 'Devlin', NULL, 'Google AI Language'),
(5, 'Ming-Wei', 'Chang', NULL, 'Google AI Language'),
(6, 'Kaiming', 'He', NULL, 'Meta AI (FAIR)'),
(7, 'Xiangyu', 'Zhang', NULL, 'Megvii Technology'),
(8, 'Shaoqing', 'Ren', NULL, 'University of Science and Technology of China'),
(9, 'Jian', 'Sun', NULL, 'Megvii Technology'),
(10, 'Tom', 'Brown', NULL, 'OpenAI'),
(11, 'Benjamin', 'Mann', NULL, 'OpenAI'),
(12, 'Dario', 'Amodei', NULL, 'Anthropic'),
(13, 'Jeffrey', 'Dean', NULL, 'Google'),
(14, 'Sanjay', 'Ghemawat', NULL, 'Google'),
(15, 'Werner', 'Vogels', NULL, 'Amazon'),
(16, 'Giuseppe', 'DeCandia', NULL, 'Amazon'),
(17, 'Yann', 'LeCun', NULL, 'Meta AI / NYU'),
(18, 'Yoshua', 'Bengio', NULL, 'Mila / University of Montreal'),
(19, 'Geoffrey', 'Hinton', NULL, 'University of Toronto'),
(20, 'Alex', 'Krizhevsky', NULL, 'University of Toronto'),
(21, 'Ilya', 'Sutskever', NULL, 'OpenAI'),
(22, 'Ian', 'Goodfellow', NULL, 'DeepMind'),
(23, 'Jean', 'Pouget-Abadie', NULL, 'University of Montreal'),
(24, 'Alec', 'Radford', NULL, 'OpenAI'),
(25, 'Jeff', 'Wu', NULL, 'OpenAI')
ON CONFLICT DO NOTHING;

-- Papers
INSERT INTO paper (paper_id, title, abstract, pub_year, doi, citation_count, venue_id) VALUES
(1, 'Attention Is All You Need', 'The dominant sequence transduction models are based on complex recurrent or convolutional neural networks. We propose a new simple network architecture, the Transformer, based solely on attention mechanisms.', 2017, '10.48550/arXiv.1706.03762', 120000, 1),
(2, 'BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding', 'We introduce a new language representation model called BERT. BERT is designed to pre-train deep bidirectional representations from unlabeled text.', 2019, '10.18653/v1/N19-1423', 95000, 4),
(3, 'Deep Residual Learning for Image Recognition', 'We present a residual learning framework to ease the training of networks that are substantially deeper than those used previously.', 2016, '10.1109/CVPR.2016.90', 180000, 3),
(4, 'Language Models are Few-Shot Learners', 'We demonstrate that scaling up language models greatly improves task-agnostic few-shot performance. We train GPT-3 with 175 billion parameters.', 2020, '10.48550/arXiv.2005.14165', 45000, 1),
(5, 'MapReduce: Simplified Data Processing on Large Clusters', 'MapReduce is a programming model for processing and generating large data sets with a parallel distributed algorithm on a cluster.', 2004, '10.1145/1327452.1327492', 35000, 7),
(6, 'Dynamo: Amazon''s Highly Available Key-value Store', 'This paper presents the design and implementation of Dynamo, a highly available key-value storage system used by Amazon core services.', 2007, '10.1145/1294261.1294281', 8000, 8),
(7, 'ImageNet Classification with Deep Convolutional Neural Networks', 'We trained a large deep convolutional neural network to classify the 1.2 million images in the ImageNet LSVRC-2010 contest into 1000 classes.', 2012, '10.1145/3065386', 130000, 1),
(8, 'Generative Adversarial Nets', 'We propose a new framework for estimating generative models via an adversarial process with two models: a generative model G and a discriminative model D.', 2014, '10.48550/arXiv.1406.2661', 60000, 1),
(9, 'Deep Learning', 'Deep learning allows computational models composed of multiple processing layers to learn representations of data with multiple levels of abstraction.', 2015, '10.1038/nature14539', 75000, 6),
(10, 'Language Models are Unsupervised Multitask Learners', 'We demonstrate that language models begin to learn NLP tasks without any explicit supervision when trained on a large WebText dataset.', 2019, NULL, 25000, 5),
(11, 'Dropout: A Simple Way to Prevent Neural Networks from Overfitting', 'We present dropout, a simple regularization technique. The key idea is to randomly drop units during training.', 2014, NULL, 38000, 10),
(12, 'Adam: A Method for Stochastic Optimization', 'We introduce Adam, an algorithm for first-order gradient-based optimization based on adaptive estimates of lower-order moments.', 2015, '10.48550/arXiv.1412.6980', 170000, 9),
(13, 'Batch Normalization: Accelerating Deep Network Training', 'Training Deep Neural Networks is complicated by internal covariate shift. We address this by normalizing layer inputs.', 2015, '10.48550/arXiv.1502.03167', 55000, 2),
(14, 'An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale', 'We show that a pure transformer applied directly to sequences of image patches performs very well on image classification. Vision Transformer (ViT).', 2021, '10.48550/arXiv.2010.11929', 30000, 9),
(15, 'Sequence to Sequence Learning with Neural Networks', 'We present a general end-to-end approach to sequence learning using a multilayered LSTM to map input sequences to vectors of fixed dimensionality.', 2014, '10.48550/arXiv.1409.3215', 22000, 1)
ON CONFLICT DO NOTHING;

-- Paper-Author links
INSERT INTO paper_author (paper_id, author_id, author_order) VALUES
(1,1,1),(1,2,2),(1,3,3),(2,4,1),(2,5,2),(3,6,1),(3,7,2),(3,8,3),(3,9,4),
(4,10,1),(4,11,2),(4,12,3),(5,13,1),(5,14,2),(6,16,1),(6,15,2),
(7,20,1),(7,21,2),(7,19,3),(8,22,1),(8,23,2),(8,18,3),
(9,17,1),(9,18,2),(9,19,3),(10,24,1),(10,25,2),(10,21,3),
(11,19,1),(12,18,1),(13,21,1),(14,1,1),(15,21,1),(15,19,2)
ON CONFLICT DO NOTHING;

-- Citations
INSERT INTO citation (citing_paper_id, cited_paper_id) VALUES
(2,1),(4,1),(4,2),(4,10),(14,1),(14,3),(3,7),(8,9),(10,1),(10,2),
(13,11),(13,12),(14,12),(14,13),(15,7),(15,9),(2,15),(4,8),(4,9),(1,15)
ON CONFLICT DO NOTHING;

-- Users
INSERT INTO "user" (user_id, username, email, password_hash, full_name, affiliation) VALUES
(1, 'dhanush', 'dhanush@fiu.edu', 'pbkdf2_hash_placeholder', 'Dhanush Nagarajan', 'Florida International University'),
(2, 'alice_ml', 'alice@stanford.edu', 'pbkdf2_hash_placeholder', 'Alice Chen', 'Stanford University'),
(3, 'bob_sys', 'bob@mit.edu', 'pbkdf2_hash_placeholder', 'Bob Martinez', 'MIT')
ON CONFLICT DO NOTHING;

-- Reading Lists
INSERT INTO reading_list (list_id, name, description, is_public, owner_id) VALUES
(1, 'Transformer Papers', 'Key papers on the Transformer architecture and its applications', TRUE, 1),
(2, 'Deep Learning Foundations', 'Foundational papers in deep learning', TRUE, 2),
(3, 'Systems Papers', 'Distributed systems and infrastructure papers', FALSE, 3)
ON CONFLICT DO NOTHING;

-- List-Paper links
INSERT INTO list_paper (list_id, paper_id) VALUES
(1,1),(1,2),(1,4),(1,14),(2,7),(2,8),(2,9),(2,11),(2,12),(3,5),(3,6)
ON CONFLICT DO NOTHING;

-- User Library
INSERT INTO user_library (user_id, paper_id, notes) VALUES
(1, 1, 'The foundational Transformer paper - must read for NLP'),
(1, 2, 'BERT builds on Transformers for bidirectional pre-training'),
(1, 3, 'Introduced residual connections - key for training deep networks'),
(1, 4, 'GPT-3 shows emergent few-shot abilities from scale'),
(2, 7, 'AlexNet - started the deep learning revolution in vision'),
(2, 9, 'Great survey of deep learning by the three pioneers'),
(2, 12, 'Adam optimizer - used in almost every project'),
(3, 5, 'MapReduce - the paper that defined big data processing'),
(3, 6, 'Dynamo - foundational for NoSQL databases')
ON CONFLICT DO NOTHING;

-- Update sequences
SELECT setval(pg_get_serial_sequence('venue', 'venue_id'), (SELECT MAX(venue_id) FROM venue));
SELECT setval(pg_get_serial_sequence('author', 'author_id'), (SELECT MAX(author_id) FROM author));
SELECT setval(pg_get_serial_sequence('paper', 'paper_id'), (SELECT MAX(paper_id) FROM paper));
SELECT setval(pg_get_serial_sequence('user', 'user_id'), (SELECT MAX(user_id) FROM "user"));
SELECT setval(pg_get_serial_sequence('reading_list', 'list_id'), (SELECT MAX(list_id) FROM reading_list));
