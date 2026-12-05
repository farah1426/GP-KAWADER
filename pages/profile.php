<?php
declare(strict_types=1);

if (session_status() === PHP_SESSION_NONE) {
    session_start();
}

$isApiRequest = array_key_exists("action", $_GET)
    || ($_SERVER["REQUEST_METHOD"] ?? "GET") !== "GET";

if ($isApiRequest) {
    header("Content-Type: application/json; charset=utf-8");
    header("Cache-Control: no-store");

    function sendJson(array $data, int $status = 200): void
    {
        http_response_code($status);
        echo json_encode($data, JSON_UNESCAPED_UNICODE);
        exit;
    }

    function checkCsrf(): void
    {
        $token = $_SERVER["HTTP_X_CSRF_TOKEN"] ?? "";
        if (!hash_equals($_SESSION["profile_csrf"], $token)) {
            sendJson(["message" => "Please refresh the page and try again."], 403);
        }
    }

    function readProfileJson(): array
    {
        $body = file_get_contents("php://input", false, null, 0, 8193);
        if ($body === false || strlen($body) > 8192) {
            sendJson(["message" => "Invalid request."], 400);
        }

        try {
            $data = json_decode($body, true, 32, JSON_THROW_ON_ERROR);
        } catch (JsonException $error) {
            sendJson(["message" => "Invalid request."], 400);
        }

        if (!is_array($data)) {
            sendJson(["message" => "Invalid request."], 400);
        }

        return $data;
    }

    function textLength(string $text): int
    {
        $length = preg_match_all('/./us', $text);
        return $length === false ? PHP_INT_MAX : $length;
    }

    function getSavedCV(PDO $pdo, int $profileId): ?array
    {
        $statement = $pdo->prepare(
            "SELECT cv_id, file_name, file_size
             FROM cv_file
             WHERE profile_id = ?
             ORDER BY cv_id DESC
             LIMIT 1"
        );
        $statement->execute([$profileId]);
        $cv = $statement->fetch(PDO::FETCH_ASSOC);

        return $cv ? [
            "cvId" => (int) $cv["cv_id"],
            "originalName" => $cv["file_name"],
            "sizeBytes" => (int) $cv["file_size"]
        ] : null;
    }

    function photoFile(string $root, ?string $path): ?string
    {
        if (!$path || !preg_match('~^photos/[a-f0-9]{32}\.jpg$~', $path)) {
            return null;
        }

        return $root . DIRECTORY_SEPARATOR
            . str_replace("/", DIRECTORY_SEPARATOR, $path);
    }

    function getUpload(string $field, int $maxSize, string $errorMessage = "Please upload a valid file."): array
    {
        $file = $_FILES[$field] ?? null;

        if (
            !$file ||
            !is_array($file) ||
            !isset($file["error"]) ||
            is_array($file["error"]) ||
            $file["error"] !== UPLOAD_ERR_OK
        ) {
            sendJson(["message" => $errorMessage], 422);
        }

        if (!is_uploaded_file($file["tmp_name"])) {
            sendJson(["message" => $errorMessage], 422);
        }

        $size = filesize($file["tmp_name"]);
        if ($size === false || $size === 0 || $size > $maxSize) {
            sendJson(["message" => $errorMessage], 422);
        }

        $file["size"] = $size;
        return $file;
    }

    function createFolder(string $folder): void
    {
        if (!is_dir($folder) && !mkdir($folder, 0700, true) && !is_dir($folder)) {
            throw new RuntimeException("Unable to create storage folder.");
        }
    }

    $userId = filter_var(
        $_SESSION["user_id"] ?? null,
        FILTER_VALIDATE_INT,
        ["options" => ["min_range" => 1]]
    );

    if ($userId === false || $userId === null) {
        sendJson(["message" => "Please sign in to access your profile."], 401);
    }

    $pdo = null;
    $newFile = null;
    $fileSaved = false;

    try {
        require __DIR__ . "/../Database_kawader/db.php";

        $statement = $pdo->prepare(
            "SELECT u.full_name, u.email,
                    p.profile_id, p.phone, p.photo_path
             FROM `user` u
             LEFT JOIN candidate_profile p ON p.user_id = u.user_id
             WHERE u.user_id = ? AND u.role = 'candidate'"
        );
        $statement->execute([$userId]);
        $candidate = $statement->fetch(PDO::FETCH_ASSOC);

        if (!$candidate) {
            sendJson(["message" => "Candidate access is required."], 403);
        }

        if (!$candidate["profile_id"]) {
            sendJson(["message" => "Your candidate profile has not been created."], 409);
        }

        $profileId = (int) $candidate["profile_id"];

        if (empty($_SESSION["profile_csrf"])) {
            $_SESSION["profile_csrf"] = bin2hex(random_bytes(32));
        }

        $method = $_SERVER["REQUEST_METHOD"];
        $action = $_GET["action"] ?? "profile";
        $allowed = [
            "profile" => ["GET", "PUT"],
            "verify_email" => ["POST"],
            "cv" => ["GET", "POST"],
            "cv_view" => ["GET"],
            "cv_save" => ["POST"], "cv_cancel" => ["POST"],
            "photo" => ["GET", "POST", "DELETE"]
        ];

        if (!is_string($action) || !isset($allowed[$action])) {
            sendJson(["message" => "Unknown action."], 404);
        }

        if (!in_array($method, $allowed[$action], true)) {
            header("Allow: " . implode(", ", $allowed[$action]));
            sendJson(["message" => "Method not allowed."], 405);
        }

        if ($method !== "GET") {
            checkCsrf();
        }

        $projectRoot = dirname(__DIR__);
        $storageRoot = getenv("KAWADER_STORAGE_DIR")
            ?: dirname($projectRoot) . DIRECTORY_SEPARATOR
                . basename($projectRoot) . "-storage";

        $cvFolder = $projectRoot . DIRECTORY_SEPARATOR . "uploads" . DIRECTORY_SEPARATOR . "cvs";
        if ($action === "cv_view") {
            $statement = $pdo->prepare("SELECT file_name, file_path FROM cv_file WHERE profile_id = ? ORDER BY cv_id DESC LIMIT 1");
            $statement->execute([$profileId]);
            $cv = $statement->fetch(PDO::FETCH_ASSOC);
            $root = realpath($cvFolder);
            $path = $cv ? realpath($projectRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $cv['file_path'])) : false;
            if (!$root || !$path || strpos($path, $root . DIRECTORY_SEPARATOR) !== 0 || !is_file($path) || !is_readable($path) || strtolower(pathinfo($path, PATHINFO_EXTENSION)) !== 'pdf') {
                sendJson(['message' => 'Your saved CV is not available.'], 404);
            }
            header('Content-Type: application/pdf');
            header('X-Content-Type-Options: nosniff');
            header("Content-Disposition: inline; filename=\"CV.pdf\"; filename*=UTF-8''" . rawurlencode($cv['file_name']));
            header('Content-Length: ' . filesize($path));
            readfile($path);
            exit;
        }
        if ($action === "cv_cancel") {
            $pending = $_SESSION['profile_cv_preview'] ?? null;
            if ($pending && $pending['profile'] === $profileId) {
                @unlink($cvFolder . DIRECTORY_SEPARATOR . $pending['name']);
                unset($_SESSION['profile_cv_preview']);
            }
            sendJson(['success'=>true]);
        }
        if ($action === "cv_save") {
            $data = readProfileJson();
            $pending = $_SESSION['profile_cv_preview'] ?? null;
            if (!$pending || $pending['profile'] !== $profileId || !hash_equals($pending['token'], (string)($data['token'] ?? '')) || time()-$pending['time'] > 1800 || !is_file($cvFolder . DIRECTORY_SEPARATOR . $pending['name'])) {
                sendJson(['message'=>'Your CV review has expired. Please upload your CV again.'], 422);
            }
            $pdo->beginTransaction();
            $statement = $pdo->prepare("INSERT INTO cv_file (profile_id,file_name,file_path,file_size,parse_status) VALUES (?,?,?,?,'success')");
            $statement->execute([$profileId,$pending['original'],'uploads/cvs/'.$pending['name'],$pending['size']]);
            $cvId = (int)$pdo->lastInsertId();
            $mapping = ['skills'=>['skill','skill_name',150],'languages'=>['language','language_name',100],'certifications'=>['certification','certification_name',200],'education'=>['education','description',null],'experience'=>['experience','description',null]];
            foreach ($mapping as $key=>[$table,$column,$limit]) {
                $statement = $pdo->prepare("INSERT INTO `$table` (cv_id,`$column`) VALUES (?,?)");
                foreach ($pending['sections'][$key] as $item) {
                    if ($limit !== null) $item = mb_substr($item,0,$limit);
                    $statement->execute([$cvId,$item]);
                }
            }
            $pdo->commit();
            unset($_SESSION['profile_cv_preview']);
            sendJson(['cv'=>['cvId'=>$cvId,'originalName'=>$pending['original'],'sizeBytes'=>$pending['size']]],201);
        }
        if ($action === "cv") {
            if ($method === "GET") {
                sendJson(["cv" => getSavedCV($pdo, $profileId)]);
            }

            $cvError = "Please upload a valid PDF CV (up to 5 MB).";
            $file = getUpload("cv", 5 * 1024 * 1024, $cvError);
            $temporaryPath = $file["tmp_name"];
            $originalName = basename(
                str_replace("\\", "/", (string) $file["name"])
            );

            if (
                strtolower(pathinfo($originalName, PATHINFO_EXTENSION)) !== "pdf" ||
                textLength($originalName) > 255 ||
                preg_match('/[\x00-\x1F\x7F]/', $originalName)
            ) {
                sendJson(["message" => $cvError], 422);
            }

            $mime = (new finfo(FILEINFO_MIME_TYPE))->file($temporaryPath);
            $signature = file_get_contents($temporaryPath, false, null, 0, 5);

            if ($mime !== "application/pdf" || $signature !== "%PDF-") {
                sendJson(["message" => $cvError], 422);
            }

            createFolder($cvFolder);
            $storedName = bin2hex(random_bytes(16)) . ".pdf";
            $newFile = $cvFolder . DIRECTORY_SEPARATOR . $storedName;

            if (!move_uploaded_file($temporaryPath, $newFile)) {
                throw new RuntimeException("CV upload could not be stored.");
            }

            $ch = curl_init("http://127.0.0.1:8001/api/cv/process");
            curl_setopt_array($ch, [
                CURLOPT_POST => true,
                CURLOPT_RETURNTRANSFER => true,
                CURLOPT_CONNECTTIMEOUT => 5,
                CURLOPT_TIMEOUT => 90,
                CURLOPT_HTTPHEADER => ["Content-Type: application/json"],
                CURLOPT_POSTFIELDS => json_encode([
                    "file_name" => $storedName,
                    "full_name" => $candidate["full_name"]
                ])
            ]);

            $raw = curl_exec($ch);
            $status = curl_getinfo($ch, CURLINFO_HTTP_CODE);
            curl_close($ch);

            if ($raw === false || $status === 0) {
                if ($newFile && is_file($newFile)) {
                    @unlink($newFile);
                }
                sendJson([
                    "message" => "We could not process your CV. Please try again."
                ], 503);
            }

            $result = json_decode((string) $raw, true);

            if ($status !== 200 || !is_array($result)) {
                if ($newFile && is_file($newFile)) {
                    @unlink($newFile);
                }
                sendJson([
                    "message" => "This file does not appear to be a readable CV. Please upload a valid CV."
                ], 422);
            }

            if (($result["parse_status"] ?? "") !== "success") {
                if ($newFile && is_file($newFile)) {
                    @unlink($newFile);
                }
                $reason = $result["error_code"] ?? "";
                if ($reason === "insufficient_cv_content") {
                    sendJson(["message" => "No relevant CV information found."], 422);
                }

                // Keep the same short, combined candidate-facing error used on Jobs.
                if (in_array($reason, [
                    "no_selectable_text",
                    "not_a_cv",
                    "insufficient_cv_content"
                ], true)) {
                    sendJson([
                        "message" => "This file does not appear to be a readable CV. Please upload a valid CV."
                    ], 422);
                }

                sendJson([
                    "message" => "This file does not appear to be a readable CV. Please upload a valid CV."
                ], 422);
            }

            $sections = [];
            foreach (["experience", "education", "skills", "certifications", "languages"] as $key) {
                $sections[$key] = array_values(array_filter(
                    $result[$key] ?? [],
                    "is_string"
                ));
            }

            // Match Jobs: display only sensitive categories the parser actually removed.
            $removed = is_array($result["removed"] ?? null) ? $result["removed"] : [];
            $privacyLabels = [
                "name" => "Name",
                "email" => "Email",
                "phone" => "Phone number",
                "link" => "Online links",
                "gender" => "Gender",
                "nationality" => "Nationality",
                "date_of_birth" => "Date of birth",
                "age" => "Age",
                "marital_status" => "Marital status",
                "religion" => "Religion",
                "address" => "Address",
                "national_id" => "National ID",
                "iqama" => "Iqama number",
                "passport" => "Passport number"
            ];

            $privacy = [];
            foreach ($privacyLabels as $key => $label) {
                if (
                    isset($removed[$key]) &&
                    is_numeric($removed[$key]) &&
                    (int) $removed[$key] > 0
                ) {
                    $privacy[] = $label;
                }
            }

            $old = $_SESSION["profile_cv_preview"] ?? null;
            if ($old && ($old["profile"] ?? null) === $profileId) {
                @unlink($cvFolder . DIRECTORY_SEPARATOR . $old["name"]);
            }

            $token = bin2hex(random_bytes(32));
            $_SESSION["profile_cv_preview"] = [
                "token" => $token,
                "profile" => $profileId,
                "name" => $storedName,
                "original" => $originalName,
                "size" => $file["size"],
                "sections" => $sections,
                "privacy" => $privacy,
                "time" => time()
            ];

            $fileSaved = true;
            sendJson([
                "token" => $token,
                "sections" => $sections,
                "privacy" => $privacy
            ]);
        }

        // Profile photo.
        if ($action === "photo") {
            $oldFile = photoFile($storageRoot, $candidate["photo_path"]);

            if ($method === "GET") {
                if (!$oldFile || !is_file($oldFile)) {
                    sendJson(["message" => "Photo not found."], 404);
                }

                header("Content-Type: image/jpeg");
                header("X-Content-Type-Options: nosniff");
                readfile($oldFile);
                exit;
            }

            if ($method === "DELETE") {
                $statement = $pdo->prepare(
                    "UPDATE candidate_profile SET photo_path = NULL
                     WHERE profile_id = ? AND user_id = ?"
                );
                $statement->execute([$profileId, $userId]);

                if ($oldFile && is_file($oldFile) && !unlink($oldFile)) {
                    error_log("Unable to delete old profile photo.");
                }

                sendJson(["photoUrl" => null]);
            }

            $file = getUpload("photo", 2 * 1024 * 1024);
            $info = getimagesize($file["tmp_name"]);

            if (!$info || !in_array($info[2], [IMAGETYPE_JPEG, IMAGETYPE_PNG], true)) {
                sendJson(["message" => "Choose a valid JPG or PNG."], 422);
            }

            if ($info[0] > 6000 || $info[1] > 6000 || $info[0] * $info[1] > 12000000) {
                sendJson(["message" => "Choose an image with smaller dimensions."], 422);
            }

            if (!function_exists("imagecreatefromstring")) {
                throw new RuntimeException("PHP GD extension is required.");
            }

            $image = imagecreatefromstring(file_get_contents($file["tmp_name"]));
            if (!$image) {
                sendJson(["message" => "This image could not be opened."], 422);
            }

            $scale = min(1, 800 / max($info[0], $info[1]));
            $width = max(1, (int) round($info[0] * $scale));
            $height = max(1, (int) round($info[1] * $scale));
            $output = imagecreatetruecolor($width, $height);

            imagefill($output, 0, 0, imagecolorallocate($output, 255, 255, 255));
            imagecopyresampled(
                $output, $image, 0, 0, 0, 0,
                $width, $height, $info[0], $info[1]
            );

            $folder = $storageRoot . DIRECTORY_SEPARATOR . "photos";
            createFolder($folder);
            $storedName = bin2hex(random_bytes(16)) . ".jpg";
            $relativePath = "photos/" . $storedName;
            $newFile = $folder . DIRECTORY_SEPARATOR . $storedName;

            $written = imagejpeg($output, $newFile, 85);
            imagedestroy($image);
            imagedestroy($output);

            if (!$written) {
                throw new RuntimeException("Unable to save photo.");
            }

            $statement = $pdo->prepare(
                "UPDATE candidate_profile SET photo_path = ?
                 WHERE profile_id = ? AND user_id = ?"
            );
            $statement->execute([$relativePath, $profileId, $userId]);
            $fileSaved = true;

            if ($oldFile && is_file($oldFile) && !unlink($oldFile)) {
                error_log("Unable to delete old profile photo.");
            }

            sendJson([
                "photoUrl" => "profile.php?action=photo&v="
                    . hash("sha256", $relativePath)
            ]);
        }

        // Verify the pending email before changing the saved address.
        $pending = $_SESSION["profile_email_otp"] ?? null;

        if ($pending && (
            $pending["user_id"] !== $userId ||
            $pending["old_email"] !== $candidate["email"] ||
            $pending["expires_at"] <= time()
        )) {
            unset($_SESSION["profile_email_otp"]);
            $pending = null;
        }

        if ($action === "verify_email") {
            $data = readProfileJson();
            $code = $data["code"] ?? null;

            if (!is_string($code) || !preg_match('/^[0-9]{6}$/D', $code)) {
                sendJson(["message" => "Enter the six-digit code."], 422);
            }

            if (!$pending) {
                sendJson([
                    "message" => "The code expired. Edit your profile to request a new one."
                ], 409);
            }

            if (($data["email"] ?? null) !== $pending["new_email"]) {
                sendJson([
                    "message" => "The pending email changed. Refresh and try again."
                ], 409);
            }

            if (!password_verify($code, $pending["hash"])) {
                if (--$pending["attempts_left"] === 0) {
                    unset($_SESSION["profile_email_otp"]);
                    sendJson([
                        "message" => "Too many attempts. Edit your profile to request a new code."
                    ], 429);
                }

                $_SESSION["profile_email_otp"] = $pending;
                sendJson(["message" => "Incorrect verification code."], 422);
            }

            $statement = $pdo->prepare(
                "UPDATE `user` SET email = ?
                 WHERE user_id = ? AND role = 'candidate' AND email = ?"
            );
            unset($_SESSION["profile_email_otp"]);
            $statement->execute([$pending["new_email"], $userId, $pending["old_email"]]);

            if ($statement->rowCount() !== 1) {
                sendJson([
                    "message" => "Your email changed elsewhere. Refresh and try again."
                ], 409);
            }

            $candidate["email"] = $pending["new_email"];
            $pending = null;
        }

        // Contact information.
        if ($method === "PUT") {
            $data = readProfileJson();

            if (
                !isset($data["fullName"], $data["email"], $data["phone"]) ||
                !is_string($data["fullName"]) ||
                !is_string($data["email"]) ||
                !is_string($data["phone"])
            ) {
                sendJson(["message" => "Please complete all fields."], 422);
            }

            $fullName = trim($data["fullName"]);
            $email = trim($data["email"]);
            $phone = trim($data["phone"]);

            if ($fullName === "" || textLength($fullName) > 100) {
                sendJson(["message" => "Enter a name of up to 100 characters."], 422);
            }

            if (textLength($email) > 100 || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
                sendJson(["message" => "Enter a valid email address."], 422);
            }

            $normalizedPhone = preg_replace('/[ -]/', '', $phone);
            if (!preg_match('/^(?:05[0-9]{8}|\+9665[0-9]{8})$/D', $normalizedPhone)) {
                sendJson(["message" => "Enter a valid Saudi mobile number."], 422);
            }
            $phone = $normalizedPhone;

            if (strcasecmp($email, $candidate["email"]) !== 0) {
                $statement = $pdo->prepare(
                    "SELECT 1 FROM `user` WHERE email = ? AND user_id <> ?"
                );
                $statement->execute([$email, $userId]);

                if ($statement->fetchColumn()) {
                    sendJson(["message" => "This email is already used by another account."], 409);
                }

                $now = time();
                $sendHistory = $_SESSION["profile_email_send_history"] ?? [];
                $sent = array_values(array_filter(
                    $sendHistory[$userId] ?? [],
                    static fn(int $timestamp): bool => $timestamp > $now - 3600
                ));

                if (count($sent) >= 5 || ($sent && end($sent) > $now - 60)) {
                    sendJson([
                        "message" => "Please wait before requesting another verification code."
                    ], 429);
                }

                $code = sprintf("%06d", random_int(0, 999999));
                $challenge = [
                    "user_id" => $userId,
                    "old_email" => $candidate["email"],
                    "new_email" => $email,
                    "hash" => password_hash($code, PASSWORD_DEFAULT),
                    "expires_at" => $now + 600,
                    "attempts_left" => 5
                ];

                $sent[] = $now;
                $sendHistory[$userId] = $sent;
                $_SESSION["profile_email_send_history"] = $sendHistory;

                require_once __DIR__ . "/../api/send_otp.php";
                if (!sendOtpEmail($email, $code)) {
                    sendJson([
                        "message" => "Could not send the code. Please try again later."
                    ], 503);
                }

                $_SESSION["profile_email_otp"] = $challenge;
                $pending = $challenge;
            }

            $pdo->beginTransaction();

            $statement = $pdo->prepare(
                "UPDATE `user` SET full_name = ? WHERE user_id = ? AND role = 'candidate'"
            );
            $statement->execute([$fullName, $userId]);

            $statement = $pdo->prepare(
                "UPDATE candidate_profile SET phone = ?
                 WHERE profile_id = ? AND user_id = ?"
            );
            $statement->execute([$phone, $profileId, $userId]);

            $pdo->commit();
            $candidate["full_name"] = $fullName;
            $candidate["phone"] = $phone;
        }

        sendJson([
            "fullName" => $candidate["full_name"],
            "email" => $candidate["email"],
            "pendingEmail" => $pending["new_email"] ?? null,
            "phone" => $candidate["phone"] ?? "",
            "photoUrl" => !empty($candidate["photo_path"])
                ? "profile.php?action=photo&v=" . hash("sha256", $candidate["photo_path"])
                : null,
            "csrfToken" => $_SESSION["profile_csrf"],
            "cv" => getSavedCV($pdo, $profileId)
        ]);
    } catch (Throwable $error) {
        if ($pdo instanceof PDO && $pdo->inTransaction()) {
            $pdo->rollBack();
        }

        if (!$fileSaved && $newFile && is_file($newFile)) {
            unlink($newFile);
        }

        error_log($error->getMessage());

        if ($error instanceof PDOException && ($error->errorInfo[1] ?? null) === 1062) {
            sendJson(["message" => "This email is already used by another account."], 409);
        }

        sendJson(["message" => ($action ?? "") === "cv" ? "We could not process your CV. Please try again." : "Something went wrong. Please try again."], 500);
    }
}

$pageUserId = filter_var(
    $_SESSION["user_id"] ?? null,
    FILTER_VALIDATE_INT,
    ["options" => ["min_range" => 1]]
);

if (!$pageUserId) {
    header("Location: signin.php");
    exit;
}

header("Content-Type: text/html; charset=utf-8");
header("Cache-Control: no-store");
?>
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Candidate Profile | Kawader</title>
  <link rel="stylesheet" href="style.css">
  <style>
    .candidate-profile {
      max-width: 820px;
      margin: 48px auto 64px;
      padding: 0 20px;
      color: #202052;
    }
    .candidate-profile * { box-sizing: border-box; }
    .candidate-profile [hidden] { display: none !important; }
    .candidate-profile .page-heading { margin-bottom: 24px; }
    .candidate-profile .page-heading h1 { margin: 0 0 8px; font-size: 30px; }
    .candidate-profile .muted { color: #716d83; line-height: 1.6; }
    .candidate-profile .profile-card {
      margin-bottom: 24px;
      padding: 28px;
      border: 1px solid #e7e2ee;
      border-radius: 18px;
      background: #fff;
      box-shadow: 0 6px 24px rgba(32, 32, 82, 0.04);
    }
    .candidate-profile .profile-top {
      display: flex;
      align-items: center;
      gap: 18px;
      margin-bottom: 28px;
    }
    .candidate-profile .avatar {
      width: 76px;
      height: 76px;
      flex-shrink: 0;
      display: grid;
      place-items: center;
      overflow: hidden;
      border-radius: 50%;
      background: #eee7fa;
      color: #6735ae;
      font-size: 25px;
      font-weight: 700;
    }
    .candidate-profile .avatar img { width: 100%; height: 100%; object-fit: cover; }
    .candidate-profile .identity { flex: 1; min-width: 0; }
    .candidate-profile .identity h2 {
      margin: 0 0 5px;
      font-size: 21px;
      overflow-wrap: anywhere;
    }
    .candidate-profile .identity p { margin: 0; }
    .candidate-profile .photo-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      margin-top: 8px;
    }
    .candidate-profile button { font: inherit; cursor: pointer; }
    .candidate-profile button:disabled { opacity: 0.6; cursor: wait; }
    .candidate-profile .outline-button,
    .candidate-profile .primary-button {
      min-height: 44px;
      padding: 10px 18px;
      border-radius: 10px;
      font-size: 14px;
      font-weight: 600;
    }
    .candidate-profile .outline-button {
      border: 1px solid #ddd5e9;
      background: #fff;
      color: #202052;
    }
    .candidate-profile .outline-button:hover { background: #f7f3fc; }
    .candidate-profile .primary-button {
      border: 1px solid #6735ae;
      background: #6735ae;
      color: #fff;
    }
    .candidate-profile .primary-button:hover { background: #542990; }
    .candidate-profile .text-button {
      padding: 0;
      border: 0;
      background: transparent;
      color: #6735ae;
      font-size: 12px;
      text-decoration: underline;
      text-underline-offset: 3px;
    }
    .candidate-profile button:focus-visible,
    .candidate-profile input:focus-visible {
      outline: 3px solid #b8a0e4;
      outline-offset: 3px;
    }
    .candidate-profile .details {
      display: grid;
      grid-template-columns: 120px minmax(0, 1fr);
      gap: 18px;
      margin: 0;
    }
    .candidate-profile .details dt { color: #716d83; }
    .candidate-profile .details dd { margin: 0; overflow-wrap: anywhere; }
    .candidate-profile .edit-form {
      padding-top: 24px;
      border-top: 1px solid #eee8f5;
    }
    .candidate-profile .field { margin-bottom: 18px; }
    .candidate-profile .field label {
      display: block;
      margin-bottom: 8px;
      font-size: 14px;
      font-weight: 600;
    }
    .candidate-profile .field input {
      width: 100%;
      min-height: 46px;
      padding: 11px 13px;
      border: 1px solid #d8cfe5;
      border-radius: 10px;
      background: #fff;
      color: #202052;
      font: inherit;
    }
    .candidate-profile .form-actions {
      display: flex;
      justify-content: flex-end;
      gap: 12px;
    }
    .candidate-profile .cv-heading { margin: 0 0 22px; font-size: 21px; }
    .candidate-profile .cv-row { display: flex; align-items: center; gap: 16px; }
    .candidate-profile .pdf-icon {
      width: 48px;
      height: 58px;
      flex-shrink: 0;
      display: grid;
      place-items: center;
      border-radius: 10px;
      background: #fae8ed;
      color: #a34862;
      font-size: 12px;
      font-weight: 700;
    }
    .candidate-profile .cv-info { flex: 1; min-width: 0; }
    .candidate-profile .cv-info strong {
      display: block;
      margin-bottom: 5px;
      overflow-wrap: anywhere;
    }
    .candidate-profile .cv-info p { margin: 0; font-size: 13px; }
    .candidate-profile .cv-note { margin: 20px 0 0; font-size: 13px; }
    .candidate-profile .status-message {
      margin: 16px 0;
      padding: 14px 16px;
      border-radius: 10px;
      background: #f1ebfa;
      color: #543181;
      line-height: 1.6;
    }
    .candidate-profile .status-message.error { background: #fff0f0; color: #a12e2e; }
    .candidate-profile .status-message.success { background: #edf8f1; color: #24663f; }
    .candidate-profile .preview-note { margin-top: 20px; font-size: 13px; }
    #privacyReview { margin-top:14px; padding:10px 12px; border:1px solid #dcebe2; background:#f7fbf8; border-radius:9px; }
    #privacyReview .privacy-heading { display:flex; align-items:center; gap:7px; font-size:13px; font-weight:650; color:#245b3b; margin:0 0 5px; }
    #privacyReview .privacy-result { margin:0; color:#43534a; font-size:12px; line-height:1.45; }
    #privacyReview .privacy-items { display:flex; flex-wrap:wrap; gap:5px; margin-top:6px; }
    #privacyReview .privacy-item { display:inline-flex; align-items:center; padding:3px 8px; border-radius:20px; background:#e5f3e9; color:#27623d; font-size:11px; font-weight:600; }

    @media (max-width: 600px) {
      .candidate-profile { margin-top: 28px; padding: 0 16px; }
      .candidate-profile .profile-card { padding: 20px; }
      .candidate-profile .profile-top,
      .candidate-profile .cv-row { flex-wrap: wrap; }
      .candidate-profile .identity { flex-basis: calc(100% - 94px); }
      .candidate-profile #editButton,
      .candidate-profile #uploadButton { width: 100%; }
      .candidate-profile .details {
        grid-template-columns: 80px minmax(0, 1fr);
        gap: 16px;
        font-size: 14px;
      }
    }
    .candidate-profile .inline-field-error { color: #a12e2e; font-size: 13px; margin: 4px 0 0; }
    .candidate-profile input[aria-invalid="true"] { border-color: #b83232; }
  </style>
</head>
<body>
  <div id="site-header" data-menu="candidate" data-active="profile"></div>

  <main class="candidate-profile">
    <div class="page-heading">
      <h1>My Profile</h1>
      <p class="muted">Manage your contact information and saved CV.</p>
    </div>

    <section class="profile-card" aria-labelledby="candidateName">
      <div class="profile-top">
        <div class="avatar">
          <span id="avatarInitials">?</span>
          <img id="avatarImage" alt="Your profile picture" hidden>
        </div>
        <div class="identity">
          <h2 id="candidateName">Candidate Profile</h2>
          <p class="muted">Your personal information</p>
          <div class="photo-actions">
            <button type="button" class="text-button" id="photoButton">Upload photo</button>
            <button type="button" class="text-button" id="removePhotoButton" hidden>
              Remove photo
            </button>
          </div>
          <input type="file" id="photoInput" accept="image/jpeg,image/png" hidden>
        </div>
        <button type="button" class="outline-button" id="editButton">Edit profile</button>
      </div>

      <dl class="details" id="profileDetails">
        <dt>Email</dt>
        <dd id="candidateEmail">—</dd>
        <dt>Phone</dt>
        <dd id="candidatePhone">—</dd>
      </dl>

      <form id="profileForm" class="edit-form" novalidate hidden>
        <div class="field">
          <label for="fullName">Full name</label>
          <input type="text" id="fullName" name="fullName"
                 autocomplete="name" maxlength="100" required aria-describedby="fullNameError">
          <p id="fullNameError" class="inline-field-error" role="alert" hidden></p>
        </div>
        <div class="field">
          <label for="email">Email</label>
          <input type="email" id="email" name="email"
                 autocomplete="email" maxlength="100" required aria-describedby="emailError">
          <p id="emailError" class="inline-field-error" role="alert" hidden></p>
        </div>
        <div class="field">
          <label for="phone">Phone number</label>
          <input type="tel" id="phone" name="phone" autocomplete="tel"
                 maxlength="20" placeholder="+966 5X XXX XXXX" required aria-describedby="phoneError">
          <p id="phoneError" class="inline-field-error" role="alert" hidden></p>
        </div>
        <div class="form-actions">
          <button type="button" class="outline-button" id="cancelButton">Cancel</button>
          <button type="submit" class="primary-button" id="saveButton">Save changes</button>
        </div>
      </form>

      <form id="emailOtpForm" class="edit-form" novalidate hidden>
        <h3>Verify new email</h3>
        <p id="emailOtpHint" class="muted">
          Enter the 6-digit code sent to
          <strong id="emailOtpAddress" style="overflow-wrap: anywhere;"></strong>.
        </p>
        <div class="field">
          <label for="emailOtpCode">Verification code</label>
          <input id="emailOtpCode" type="text" inputmode="numeric"
                 autocomplete="one-time-code" pattern="[0-9]{6}" maxlength="6"
                 placeholder="Enter code"
                 aria-describedby="emailOtpHint emailOtpError" required>
          <p id="emailOtpError" class="inline-field-error" role="alert" hidden></p>
        </div>
        <button type="submit" class="primary-button" id="verifyEmailButton">
          Verify and update email
        </button>
      </form>
    </section>

    <section class="profile-card" aria-labelledby="cvHeading">
      <h2 class="cv-heading" id="cvHeading">My CV</h2>
      <div class="cv-row">
        <div class="pdf-icon" aria-hidden="true">PDF</div>
        <div class="cv-info">
          <strong id="cvName">No CV uploaded yet</strong>
          <p class="muted" id="cvDetails">PDF only · Up to 5 MB</p>
        </div>
        <button type="button" class="outline-button" id="viewCVButton" hidden>View CV</button>
        <button type="button" class="outline-button" id="uploadButton">Upload CV</button>
      </div>
      <input type="file" id="cvInput" accept="application/pdf,.pdf,image/*,.jpg,.jpeg,.png,.webp" hidden>
      <p class="muted cv-note">You can use your saved CV when applying for jobs.</p>
    </section>

    <p id="message" class="status-message" role="status" aria-live="polite" hidden></p>
    <p class="muted preview-note" id="previewNote" hidden>
      Preview mode: changes are temporary and reset when you refresh.
      Permanent saving requires the PHP backend.
    </p>
  </main>

<dialog id="cvReviewDialog" style="width:min(460px,92vw);max-height:85vh;border:0;border-radius:16px;padding:22px;box-shadow:0 12px 50px #0003;color:#252039">
<h3 style="font-size:18px;margin:0 0 12px">CV Review</h3>
<p id="reviewFile" style="font-size:13px;font-weight:600;overflow-wrap:anywhere"></p>
<div id="privacyReview" hidden aria-live="polite"></div>
<h4 style="font-size:14px;margin:14px 0 8px">Extracted information</h4>
<div id="reviewSections" style="margin:8px 0;max-height:40vh;overflow:auto"></div>
<p id="reviewError" role="status" style="font-size:12px;color:#a22"></p>
<div style="display:flex;gap:8px;justify-content:flex-end"><button type="button" class="outline-button" id="reviewCancel">Cancel</button><button type="button" class="btn-primary" id="reviewSave">Save Changes</button></div>
</dialog>
<dialog id="cvSuccessDialog" style="width:min(400px,90vw);border:0;border-radius:16px;padding:28px;text-align:center;box-shadow:0 12px 50px #0003"><div style="font-size:32px;color:#237448">✓</div><h3 style="font-size:18px">CV Updated Successfully!</h3><button type="button" class="btn-primary" id="cvDone">Done</button></dialog>
<style>dialog::backdrop{background:#19142b66} #reviewSections details{border:1px solid #e4e0ed;border-radius:8px;margin:6px 0;padding:9px;font-size:13px} #reviewSections summary{cursor:pointer;font-weight:600} #reviewSections p{font-size:12px;white-space:pre-wrap;overflow-wrap:anywhere;margin:7px 0}</style>
  <div id="site-footer"></div>
  <script src="layout.js"></script>
  <script>
    (() => {
      "use strict";

      const API = {
        profile: "profile.php?action=profile",
        cv: "profile.php?action=cv",
        photo: "profile.php?action=photo",
        verifyEmail: "profile.php?action=verify_email"
      };

      const previewMode = location.protocol === "file:";
      const MAX_CV_SIZE = 5 * 1024 * 1024;
      const MAX_PHOTO_SIZE = 2 * 1024 * 1024;
      let currentProfile = null;
      let previewPhotoURL = null;

      const ids = [
        "candidateName", "candidateEmail", "candidatePhone",
        "avatarInitials", "avatarImage", "photoButton",
        "removePhotoButton", "photoInput", "editButton",
        "profileDetails", "profileForm", "fullName", "email",
        "phone", "cancelButton", "saveButton", "uploadButton",
        "cvInput", "cvName", "cvDetails", "viewCVButton", "message", "previewNote",
        "emailOtpForm", "emailOtpAddress", "emailOtpCode",
        "emailOtpError", "verifyEmailButton"
      ];

      const elements = Object.fromEntries(
        ids.map(id => [id, document.getElementById(id)])
      );

      function showMessage(text, type = "") {
        elements.message.textContent = text;
        elements.message.className = "status-message " + type;
        elements.message.hidden = !text;
      }

      function fieldError(id, message = "") {
        const input = elements[id];
        const error = document.getElementById(id + "Error");
        error.textContent = message;
        error.hidden = !message;
        input.setAttribute("aria-invalid", message ? "true" : "false");
      }
      const profileFields = ["fullName", "email", "phone"];
      function clearFieldErrors() { profileFields.forEach(id => fieldError(id)); }
      profileFields.forEach(id => elements[id].addEventListener("input", () => fieldError(id)));
      function showOtpError(message = "") {
        elements.emailOtpCode.setAttribute("aria-invalid", message ? "true" : "false");
        elements.emailOtpError.hidden = !message;
        elements.emailOtpError.textContent = message;
      }

      function getInitials(name) {
        return String(name || "")
          .trim()
          .split(/\s+/)
          .filter(Boolean)
          .slice(0, 2)
          .map(part => Array.from(part)[0])
          .join("")
          .toUpperCase() || "?";
      }

      function formatSize(bytes) {
        // Always show MB (CVs are limited to 5 MB), e.g. 0.35 MB or 2.40 MB
        const mb = bytes / (1024 * 1024);
        return (mb > 0 && mb < 0.01 ? "0.01" : mb.toFixed(2)) + " MB";
      }

      function formatDate(value) {
        const date = new Date(String(value).replace(" ", "T"));
        return Number.isNaN(date.getTime())
          ? ""
          : date.toLocaleDateString("en-GB", {
              day: "numeric", month: "short", year: "numeric"
            });
      }

      function renderPhoto() {
        const photoURL = currentProfile.photoUrl || "";
        elements.avatarInitials.textContent = getInitials(currentProfile.fullName);
        elements.avatarInitials.hidden = Boolean(photoURL);
        elements.avatarImage.hidden = !photoURL;

        if (photoURL) {
          elements.avatarImage.src = photoURL;
        } else {
          elements.avatarImage.removeAttribute("src");
        }

        elements.photoButton.textContent = photoURL ? "Change photo" : "Upload photo";
        elements.removePhotoButton.hidden = !photoURL;
      }

      function renderCV(cv) {
        elements.viewCVButton.hidden = !cv || previewMode;
        elements.cvName.textContent = cv ? cv.originalName : "No CV uploaded yet";
        elements.uploadButton.textContent = cv ? "Replace CV" : "Upload CV";

        if (!cv) {
          elements.cvDetails.textContent = "PDF only · Up to 5 MB";
          return;
        }

        const details = [];

        if (cv.uploadedAt) {
          const date = formatDate(cv.uploadedAt);
          if (date) details.push("Uploaded " + date);
        }

        if (cv.sizeBytes != null) {
          const size = Number(cv.sizeBytes);
          if (Number.isFinite(size)) details.push(formatSize(size));
        }

        elements.cvDetails.textContent = details.join(" · ");
      }

      function renderProfile(profile) {
        currentProfile = profile;
        elements.emailOtpForm.hidden = !profile.pendingEmail;
        elements.emailOtpAddress.textContent = profile.pendingEmail || "";
        elements.emailOtpCode.value = "";
        showOtpError();

        elements.candidateName.textContent = profile.fullName || "Candidate Profile";
        elements.candidateEmail.textContent = profile.email || "—";
        elements.candidatePhone.textContent = profile.phone || "—";
        renderPhoto();
        renderCV(profile.cv || null);
      }

      function setBusy(busy) {
        [
          "editButton", "saveButton", "cancelButton", "uploadButton",
          "photoButton", "removePhotoButton", "verifyEmailButton"
        ].forEach(id => {
          elements[id].disabled = busy;
        });
      }

      function csrfHeaders() {
        return currentProfile && currentProfile.csrfToken
          ? { "X-CSRF-Token": currentProfile.csrfToken }
          : {};
      }

      async function request(url, options = {}) {
        const response = await fetch(url, {
          credentials: "same-origin",
          ...options
        });

        let data;
        try {
          data = await response.json();
        } catch {
          throw new Error("Something went wrong. Please try again.");
        }

        if (!response.ok) {
          throw new Error(data.message || "Something went wrong. Please try again.");
        }

        return data;
      }

      function openEditor() {
        if (!currentProfile) {
          showMessage("Please wait until your profile loads.", "error");
          return;
        }

        clearFieldErrors();
        elements.fullName.value = currentProfile.fullName || "";
        elements.email.value = currentProfile.email || "";
        elements.phone.value = currentProfile.phone || "";
        elements.profileDetails.hidden = true;
        elements.profileForm.hidden = false;
        elements.editButton.hidden = true;
        showMessage("");
        elements.fullName.focus();
      }

      function closeEditor() {
        clearFieldErrors();
        elements.profileDetails.hidden = false;
        elements.profileForm.hidden = true;
        elements.editButton.hidden = false;
      }

      elements.editButton.addEventListener("click", openEditor);
      elements.cancelButton.addEventListener("click", closeEditor);

      elements.profileForm.addEventListener("submit", async event => {
        event.preventDefault();

        const profile = {
          fullName: elements.fullName.value.trim(),
          email: elements.email.value.trim(),
          phone: elements.phone.value.trim()
        };

        clearFieldErrors();
        showMessage("");
        const errors = {};
        if (!profile.fullName) errors.fullName = "Full name is required.";
        else if (profile.fullName.length > 100) errors.fullName = "Enter a name of up to 100 characters.";
        if (!profile.email) errors.email = "Email is required.";
        else if (elements.email.validity.typeMismatch || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(profile.email) || profile.email.length > 100) errors.email = "Enter a valid email address.";
        const normalizedPhone = profile.phone.replace(/[ -]/g, "");
        if (!profile.phone) errors.phone = "Phone number is required.";
        else if (!/^(?:05[0-9]{8}|\+9665[0-9]{8})$/.test(normalizedPhone)) errors.phone = "Enter a valid Saudi mobile number.";
        for (const [id, message] of Object.entries(errors)) fieldError(id, message);
        if (Object.keys(errors).length) {
          elements[Object.keys(errors)[0]].focus();
          return;
        }

        if (previewMode) {
          renderProfile({ ...currentProfile, ...profile });
          closeEditor();
          showMessage("Preview updated. These changes are not saved to the database.", "success");
          return;
        }

        setBusy(true);
        showMessage("Saving your changes...");

        try {
          const data = await request(API.profile, {
            method: "PUT",
            headers: { "Content-Type": "application/json", ...csrfHeaders() },
            body: JSON.stringify(profile)
          });

          renderProfile(data);
          closeEditor();

          if (data.pendingEmail && data.pendingEmail === profile.email) {
            showMessage("Verification code requested. Check your new inbox.", "success");
            elements.emailOtpCode.focus();
          } else {
            showMessage("Your profile has been updated.", "success");
          }
        } catch (error) {
          const message = error.message;
          const id = message === "Enter a name of up to 100 characters." ? "fullName" :
            message === "Enter a valid Saudi mobile number." ? "phone" :
            ["Enter a valid email address.", "This email is already used by another account."].includes(message) ? "email" : null;
          if (id) { fieldError(id, message); elements[id].focus(); }
          else showMessage(message, "error");
        } finally {
          setBusy(false);
        }
      });

      elements.emailOtpCode.addEventListener("input", () => showOtpError());

      elements.emailOtpForm.addEventListener("submit", async event => {
        event.preventDefault();
        showOtpError();
        const code = elements.emailOtpCode.value.trim();
        if (!/^[0-9]{6}$/.test(code)) {
          showOtpError(code ? "Enter a valid 6-digit code." : "Verification code is required.");
          elements.emailOtpCode.focus();
          return;
        }

        showMessage("");
        setBusy(true);

        try {
          const data = await request(API.verifyEmail, {
            method: "POST",
            headers: { "Content-Type": "application/json", ...csrfHeaders() },
            body: JSON.stringify({
              code: elements.emailOtpCode.value.trim(),
              email: currentProfile.pendingEmail
            })
          });

          renderProfile(data);
          showMessage("Your new email is verified and saved.", "success");
        } catch (error) {
          showOtpError(error.message);
          elements.emailOtpCode.focus();
        } finally {
          setBusy(false);
        }
      });

      const reviewDialog = document.getElementById('cvReviewDialog');
      const successDialog = document.getElementById('cvSuccessDialog');
      const reviewSave = document.getElementById('reviewSave');
      const reviewCancel = document.getElementById('reviewCancel');
      let reviewToken = null;
      function openCVReview(name, data) {
        reviewToken = data.token;
        document.getElementById("reviewFile").textContent = name;
        document.getElementById("reviewError").textContent = "";

        const privacy = document.getElementById("privacyReview");
        privacy.replaceChildren();
        const privacyHeading = document.createElement("div");
        privacyHeading.className = "privacy-heading";
        privacyHeading.textContent = "Privacy check";
        privacy.append(privacyHeading);

        const privacyResult = document.createElement("p");
        privacyResult.className = "privacy-result";
        if (Array.isArray(data.privacy) && data.privacy.length) {
          privacyResult.textContent = "Removed from your CV:";
          const privacyItems = document.createElement("div");
          privacyItems.className = "privacy-items";
          data.privacy.forEach(label => {
            const item = document.createElement("span");
            item.className = "privacy-item";
            item.textContent = label;
            privacyItems.append(item);
          });
          privacy.append(privacyResult, privacyItems);
        } else {
          privacyResult.textContent = "No sensitive information detected.";
          privacy.append(privacyResult);
        }
        privacy.hidden = false;

        const container = document.getElementById("reviewSections");
        container.replaceChildren();
        for (const key of ["experience", "education", "skills", "certifications", "languages"]) {
          const details = document.createElement("details");
          details.open = key === "experience";
          const summary = document.createElement("summary");
          const items = Array.isArray(data.sections[key]) ? data.sections[key] : [];
          summary.textContent = key[0].toUpperCase() + key.slice(1) + " (" + items.length + ")";
          details.append(summary);
          const list = document.createElement("ul");
          for (const item of (items.length ? items : ["No information extracted."])) {
            const li = document.createElement("li");
            li.textContent = item;
            list.append(li);
          }
          details.append(list);
          container.append(details);
        }
        reviewDialog.showModal();
      }
      reviewDialog.addEventListener('cancel',e=>{e.preventDefault(); if(!reviewCancel.disabled) reviewCancel.click();});
      reviewCancel.addEventListener('click',async()=>{
        reviewCancel.disabled=reviewSave.disabled=true;
        try { await request('profile.php?action=cv_cancel',{method:'POST',headers:csrfHeaders()}); reviewToken=null; reviewDialog.close(); }
        catch(e){document.getElementById('reviewError').textContent=e.message;}
        finally{reviewCancel.disabled=reviewSave.disabled=false;}
      });
      reviewSave.addEventListener('click',async()=>{
        reviewCancel.disabled=reviewSave.disabled=true;
        try { const data=await request('profile.php?action=cv_save',{method:'POST',headers:{...csrfHeaders(),'Content-Type':'application/json'},body:JSON.stringify({token:reviewToken})});
          currentProfile.cv=data.cv; renderCV(data.cv); reviewToken=null; reviewDialog.close(); successDialog.showModal();
        } catch(e){document.getElementById('reviewError').textContent=e.message;}
        finally{reviewCancel.disabled=reviewSave.disabled=false;}
      });
      document.getElementById('cvDone').addEventListener('click',()=>successDialog.close());

      elements.uploadButton.addEventListener("click", () => {
        if (currentProfile) elements.cvInput.click();
      });

      elements.viewCVButton.addEventListener("click", () => {
        window.open("profile.php?action=cv_view", "_blank", "noopener,noreferrer");
      });

      elements.cvInput.addEventListener("change", async event => {
        const file = event.target.files[0];
        if (!file) return;

        const isPdfName = file.name.toLowerCase().endsWith(".pdf");
        const isPdfMime = !file.type || file.type === "application/pdf";
        if (!isPdfName || !isPdfMime || file.size < 5 || file.size > MAX_CV_SIZE) {
          elements.cvInput.value = "";
          showMessage("Please upload a valid PDF CV (up to 5 MB).", "error");
          return;
        }

        setBusy(true);
        try {
          const signature = await file.slice(0, 5).text();
          if (signature !== "%PDF-") {
            showMessage("Please upload a valid PDF CV (up to 5 MB).", "error");
            return;
          }

          if (previewMode) {
            currentProfile.cv = {
              originalName: file.name,
              sizeBytes: file.size,
              uploadedAt: new Date().toISOString()
            };
            renderCV(currentProfile.cv);
            showMessage("CV preview updated. The file has not been uploaded or linked to Jobs.", "success");
            return;
          }

          showMessage("Processing CV...");
          const formData = new FormData();
          formData.append("cv", file);

          const data = await request(API.cv, {
            method: "POST",
            headers: csrfHeaders(),
            body: formData
          });

          showMessage("");
          openCVReview(file.name, data);

        } catch (error) {
          const message = (error instanceof Error && error.message &&
            !/failed to fetch|unexpected token|json|networkerror/i.test(error.message))
            ? error.message
            : "We could not process your CV. Please try again.";
          showMessage(message, "error");
        } finally {
          elements.cvInput.value = "";
          setBusy(false);
        }
      });

      elements.photoButton.addEventListener("click", () => {
        if (currentProfile) elements.photoInput.click();
      });

      async function validatePhoto(file) {
        if (!["image/jpeg", "image/png"].includes(file.type)) {
          throw new Error("Please choose a JPG or PNG image.");
        }

        if (file.size === 0 || file.size > MAX_PHOTO_SIZE) {
          throw new Error("Choose a non-empty image no larger than 2 MB.");
        }

        const url = URL.createObjectURL(file);
        const img = new Image();

        try {
          await new Promise((resolve, reject) => {
            img.onload = resolve;
            img.onerror = () => reject(new Error("This image could not be opened."));
            img.src = url;
          });
        } finally {
          URL.revokeObjectURL(url);
        }
      }

      function clearPreviewPhoto() {
        if (previewPhotoURL) {
          URL.revokeObjectURL(previewPhotoURL);
          previewPhotoURL = null;
        }
      }

      elements.photoInput.addEventListener("change", async event => {
        const file = event.target.files[0];
        if (!file) return;

        setBusy(true);
        try {
          await validatePhoto(file);

          if (previewMode) {
            clearPreviewPhoto();
            previewPhotoURL = URL.createObjectURL(file);
            currentProfile.photoUrl = previewPhotoURL;
            renderPhoto();
            showMessage("Photo preview updated. The image is not permanently saved.", "success");
            return;
          }

          showMessage("Uploading your photo...");
          const formData = new FormData();
          formData.append("photo", file);

          const data = await request(API.photo, {
            method: "POST",
            headers: csrfHeaders(),
            body: formData
          });

          currentProfile.photoUrl = data.photoUrl;
          renderPhoto();
          showMessage("Your photo has been updated.", "success");
        } catch (error) {
          showMessage(error.message, "error");
        } finally {
          elements.photoInput.value = "";
          setBusy(false);
        }
      });

      elements.removePhotoButton.addEventListener("click", async () => {
        if (!currentProfile) return;

        setBusy(true);
        try {
          if (!previewMode) {
            await request(API.photo, { method: "DELETE", headers: csrfHeaders() });
          }

          clearPreviewPhoto();
          currentProfile.photoUrl = null;
          renderPhoto();
          showMessage(
            previewMode ? "Photo removed from the preview." : "Your photo has been removed.",
            "success"
          );
        } catch (error) {
          showMessage(error.message, "error");
        } finally {
          setBusy(false);
        }
      });

      elements.avatarImage.addEventListener("error", () => {
        elements.avatarImage.hidden = true;
        elements.avatarInitials.hidden = false;
      });

      async function loadProfile() {
        elements.previewNote.hidden = !previewMode;

        if (previewMode) {
          elements.saveButton.textContent = "Update preview";
          renderProfile({ fullName: "", email: "", phone: "", photoUrl: null, cv: null });
          return;
        }

        setBusy(true);
        showMessage("Loading your profile...");

        try {
          const data = await request(API.profile);
          renderProfile(data);
          showMessage("");
        } catch (error) {
          showMessage(error.message, "error");
        } finally {
          setBusy(false);

          if (!currentProfile) {
            elements.editButton.disabled = true;
            elements.uploadButton.disabled = true;
            elements.photoButton.disabled = true;
          }
        }
      }

      loadProfile();
    })();
  </script>
</body>
</html>