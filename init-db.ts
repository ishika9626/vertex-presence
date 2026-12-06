import { db, initDatabase, dbHelpers } from "../lib/db"

console.log("🔄 Initializing database with sample data...")

// Initialize schema
initDatabase()

// Insert sample subjects
const subjects = [
  { code: "DBMS", name: "Database Management Systems", color: "bg-blue-600" },
  { code: "ADSA", name: "Advanced Data Structures & Algorithms", color: "bg-green-600" },
  { code: "JAVA", name: "Java Programming", color: "bg-orange-600" },
  { code: "OS", name: "Operating Systems", color: "bg-purple-600" },
  { code: "CN", name: "Computer Networks", color: "bg-indigo-600" },
  { code: "SE", name: "Software Engineering", color: "bg-teal-600" },
  { code: "ML", name: "Machine Learning", color: "bg-pink-600" },
  { code: "WEB", name: "Web Development", color: "bg-cyan-600" },
  { code: "AGILE", name: "Agile Methodologies", color: "bg-yellow-600" },
  { code: "APT", name: "Aptitude", color: "bg-red-600" },
  { code: "UHV", name: "Universal Human Values", color: "bg-gray-600" },
]

subjects.forEach((subject) => {
  try {
    dbHelpers.createSubject.run(subject.code, subject.name, subject.color)
    console.log(`✅ Added subject: ${subject.code}`)
  } catch (error: any) {
    if (error.code === "SQLITE_CONSTRAINT_UNIQUE") {
      console.log(`⏭️  Subject ${subject.code} already exists`)
    } else {
      console.error(`❌ Error adding subject ${subject.code}:`, error)
    }
  }
})

// Insert sample teacher
try {
  const teacherId = dbHelpers.createUser.run(
    "teacher1",
    "password123", // In production, hash this!
    "Dr. Sarah Johnson",
    "teacher",
    null,
    "EMP001"
  )
  console.log("✅ Added teacher: Dr. Sarah Johnson")
} catch (error: any) {
  if (error.code === "SQLITE_CONSTRAINT_UNIQUE") {
    console.log("⏭️  Teacher already exists")
  } else {
    console.error("❌ Error adding teacher:", error)
  }
}

// Insert sample student
try {
  dbHelpers.createUser.run("student1", "password123", "John Doe", "student", "STUD001", null)
  console.log("✅ Added student: John Doe (STUD001)")
} catch (error: any) {
  if (error.code === "SQLITE_CONSTRAINT_UNIQUE") {
    console.log("⏭️  Student already exists")
  } else {
    console.error("❌ Error adding student:", error)
  }
}

// Get teacher and subject IDs for class creation
const teacher = dbHelpers.getUserByUsername.get("teacher1") as any
const dbmsSubject = dbHelpers.getSubjectByCode.get("DBMS") as any

if (!teacher) {
  console.error("❌ Teacher not found")
  db.close()
  process.exit(1)
}

if (!dbmsSubject) {
  console.error("❌ DBMS subject not found")
  db.close()
  process.exit(1)
}

if (teacher && dbmsSubject) {
  // Insert sample classes
  const classes = [
    {
      class_name: "24BCS-1",
      day: "Monday",
      time: "09:00 - 10:30",
      room: "Lab-101",
      student_count: 45,
      type: "Theory",
      teacher_id: teacher.id,
      subject_id: dbmsSubject.id,
    },
    {
      class_name: "24BCS-1",
      day: "Wednesday",
      time: "11:00 - 12:30",
      room: "Lab-101",
      student_count: 45,
      type: "Practical",
      teacher_id: teacher.id,
      subject_id: dbmsSubject.id,
    },
    {
      class_name: "24BCS-2",
      day: "Tuesday",
      time: "10:30 - 12:00",
      room: "Room-205",
      student_count: 42,
      type: "Theory",
      teacher_id: teacher.id,
      subject_id: dbmsSubject.id,
    },
  ]

  classes.forEach((classData) => {
    try {
      dbHelpers.createClass.run(
        classData.class_name,
        classData.day,
        classData.time,
        classData.room,
        classData.student_count,
        classData.type,
        classData.teacher_id,
        classData.subject_id
      )
      console.log(`✅ Added class: ${classData.class_name} - ${classData.day}`)
    } catch (error: any) {
      console.error(`❌ Error adding class:`, error)
    }
  })

  // Assign teacher to classes
  const teacherClasses = ["24BCS-1", "24BCS-2", "24BCS-3", "23BCS-1", "23BCS-2"]
  const insertTeacherClass = db.prepare("INSERT OR IGNORE INTO teacher_classes (teacher_id, class_name) VALUES (?, ?)")

  teacherClasses.forEach((className) => {
    try {
      insertTeacherClass.run(teacher.id, className)
      console.log(`✅ Assigned teacher to class: ${className}`)
    } catch (error) {
      console.error(`❌ Error assigning class:`, error)
    }
  })
}

console.log("\n✅ Database initialization complete!")
console.log("\n📝 Sample credentials:")
console.log("   Teacher: username='teacher1', password='password123'")
console.log("   Student: username='student1', password='password123', chipId='STUD001'")

db.close()

