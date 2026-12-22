CREATE TABLE `suggestions` (
	`id` text PRIMARY KEY NOT NULL,
	`user_id` text NOT NULL,
	`section` text NOT NULL,
	`version` text NOT NULL,
	`body` text NOT NULL,
	`created_at` integer NOT NULL
);
--> statement-breakpoint
CREATE INDEX `suggestions_created` ON `suggestions` (`created_at`);--> statement-breakpoint
CREATE INDEX `suggestions_user_created` ON `suggestions` (`user_id`,`created_at`);