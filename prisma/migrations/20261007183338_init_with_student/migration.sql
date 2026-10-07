-- CreateTable
CREATE TABLE "student" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "name" TEXT NOT NULL,
    "nick_name" TEXT NOT NULL
);

-- CreateTable
CREATE TABLE "question" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "type" TEXT NOT NULL CHECK ("type" IN ('single_choice', 'source_based_single_choice', 'blank_choice', 'shared_option_gap_filling', 'grammar_gap', 'short_answer', 'writing')),
    "metadata" JSONB,
    "content" JSONB NOT NULL,
    "created_at" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "container" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "type" TEXT NOT NULL CHECK ("type" IN ('exam_paper')),
    "metadata" JSONB,
    "content" JSONB NOT NULL,
    "created_at" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "marking_annotation" (
    "student_id" TEXT NOT NULL,
    "question_id" TEXT NOT NULL,
    "content" JSONB NOT NULL CHECK (
        json_valid("content")
        AND json_type("content") = 'object'
        AND COALESCE(json_type("content", '$.marking') = 'array', 0)
        AND COALESCE(json_type("content", '$.annotation') = 'array', 0)
    ),
    "created_at" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" DATETIME NOT NULL,

    PRIMARY KEY ("student_id", "question_id"),
    CONSTRAINT "marking_annotation_question_id_fkey" FOREIGN KEY ("question_id") REFERENCES "question" ("id") ON DELETE RESTRICT ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "note" (
    "student_id" TEXT NOT NULL,
    "id" TEXT NOT NULL,
    "type" TEXT NOT NULL CHECK ("type" IN ('vocabulary', 'phrase', 'collocation')),
    "text" TEXT NOT NULL,
    "senses" JSONB NOT NULL,
    "created_at" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" DATETIME NOT NULL,

    PRIMARY KEY ("student_id", "id")
);

-- CreateIndex
CREATE INDEX "question_type_idx" ON "question"("type");

-- CreateIndex
CREATE INDEX "container_type_idx" ON "container"("type");

-- CreateIndex
CREATE INDEX "marking_annotation_question_id_idx" ON "marking_annotation"("question_id");

-- CreateIndex
CREATE INDEX "note_student_id_type_text_idx" ON "note"("student_id", "type", "text");
