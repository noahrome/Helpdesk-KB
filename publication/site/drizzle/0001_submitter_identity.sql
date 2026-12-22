ALTER TABLE `suggestions` ADD `submitted_by_name` text NOT NULL DEFAULT 'Legacy reviewer';
ALTER TABLE `suggestions` ADD `submitted_by_email` text NOT NULL DEFAULT 'unknown@cabq.gov';
